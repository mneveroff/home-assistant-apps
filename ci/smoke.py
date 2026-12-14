"""Exercise one image inside Docker with --network none and no host devices.

A minimal loopback MQTT peer accepts the reader's CONNECT/SUBSCRIBE/PUBLISH
packets. All logger and battery data are synthetic. See README for invocation.
"""
import json
from datetime import datetime, timezone
import os
from pathlib import Path
import pty
import select
import socket
import subprocess
import sys
import time


class MQTT:
    def __init__(self, listener):
        self.client, _ = listener.accept()
        self.client.settimeout(8)
        self.stream = self.client.makefile("rb")
        self.messages = {}

    def receive(self):
        header = self.stream.read(1)[0]
        length = 0
        for shift in range(0, 28, 7):
            byte = self.stream.read(1)[0]
            length += (byte & 127) << shift
            if byte < 128:
                break
        payload = self.stream.read(length)
        kind = header >> 4
        if kind == 1:  # CONNECT
            self.client.sendall(bytes.fromhex("20020000"))
        elif kind == 8:  # SUBSCRIBE
            self.client.sendall(bytes.fromhex("9003") + payload[:2] + b"\0")
        elif kind == 3:  # PUBLISH
            end = int.from_bytes(payload[:2], "big") + 2
            topic = payload[2:end].decode()
            if header & 2:  # PUBACK for QoS 1
                self.client.sendall(bytes.fromhex("4002") + payload[end:end + 2])
                end += 2
            self.messages[topic] = payload[end:]
        else:
            raise AssertionError(f"Unexpected packet {kind}")

    def wait(self, topic, expected=None):
        deadline = time.monotonic() + 15
        while topic not in self.messages or (expected is not None and self.messages[topic] != expected):
            if time.monotonic() >= deadline:
                raise TimeoutError(topic)
            self.receive()
        return self.messages[topic]


def report(address):
    data = bytearray()
    for function, length in [(4, 36), (4, 52), (1, 18)]:
        block = bytes([address, function, length]) + bytes(length)
        crc = 65535
        for byte in block:
            crc ^= byte
            for _ in range(8):
                crc = (crc >> 1) ^ 0xa001 if crc & 1 else crc >> 1
        data += block + crc.to_bytes(2, "little")
    return data


def check_timestamp(value):
    stamp = datetime.fromisoformat(value)
    assert stamp.tzinfo == timezone.utc
    assert 0 <= time.time() - stamp.timestamp() < 15


def check_battery(peer, master):
    peer.wait("seplos/status", b"online")
    os.write(master, report(1) + report(3))
    stack = json.loads(peer.wait("seplos/stack/state"))
    assert stack["packs_reporting"] == 2
    check_timestamp(stack["oldest_block_at"])
    check_timestamp(json.loads(peer.wait("seplos/pack3/state"))["oldest_block_at"])
    peer.wait("homeassistant/sensor/seplos_pack3/soc/config")
    assert not any("seplos_pack2/" in topic for topic in peer.messages)
    peer.wait("seplos/pack3/availability", b"online")
    peer.wait("seplos/pack3/availability", b"offline")
    assert not select.select([master], [], [], 0)[0], "Unexpected serial output"


def check_logger(peer):
    peer.wait("sunsynk/status", b"online")
    assert peer.messages["sunsynk/realtime/availability"] == b"offline"
    assert peer.messages["sunsynk/settings/availability"] == b"offline"
    with socket.create_connection(("127.0.0.1", 51100), timeout=5) as logger:
        packet = bytearray(310)
        packet[:5] = bytes.fromhex("a50e010902")
        packet[9:11] = bytes.fromhex("012b")
        packet[11:21] = b"0000000001"
        packet[37:43] = bytes([28, 7, 19, 16, 10, 9])
        packet[257] = 62
        logger.sendall(packet)
        state = json.loads(peer.wait("sunsynk/realtime/state"))
        assert state["battery_soc"] == 62
        check_timestamp(state["received_at"])
        peer.wait("sunsynk/realtime/availability", b"online")
        assert peer.messages["sunsynk/settings/availability"] == b"offline"
        assert logger.recv(200)
        assert not Path("/data/telemetry").exists()


def simulate_ble():
    # Only replace the radio in this disposable image, never ship a test mode.
    Path("/app/seplos_ble.py").write_text("""
from contextlib import asynccontextmanager
import time, os, struct
@asynccontextmanager
async def connection():
    assert os.environ['SEPLOS_NAME']=='demo'
    assert 'SUPERVISOR_TOKEN' not in os.environ
    async def collect():
        status=struct.pack(">Hh15H",5310,-200,8500,10000,0,850,1000,2,3319,3031,3320,3319,3031,3031,0,80,80)
        return time.time(),{'pack_count':4},{i:(status,bytes(52),bytes(18)) for i in range(1,5)}
    yield collect
""")


def main(app):
    script = {"seplos_ble": "bridge.py", "seplos": "seplos_mqtt.py", "elinter": "elinter_local.py"}[app]
    master, slave = pty.openpty()
    os.fchmod(slave, 0o660)
    options = dict(mqtt_host="127.0.0.1", mqtt_port=1883, stale_after=5 if app == "seplos" else 900,
                   device=os.ttyname(slave), packs="auto", pack_model="Demo", publish_interval=1,
                   time_zone="Europe/London", keep_days=0, inverter_model="Demo")
    if app == "seplos_ble":
        simulate_ble()
        options.update(mode="shadow",device_name="demo",publish_interval=15,stale_after=90)
    Path("/data").mkdir()
    Path("/data/options.json").write_text(json.dumps(options))
    with socket.create_server(("127.0.0.1", 1883)) as listener:
        listener.settimeout(8)
        env = {"PATH": os.environ["PATH"], "SUPERVISOR_TOKEN": "TEST"}
        proc = subprocess.Popen([sys.executable, "/app/launch.py", script], env=env)
        try:
            peer = MQTT(listener)
            assert os.stat(f"/proc/{proc.pid}").st_uid == 65534
            if app == "seplos_ble":
                peer.wait("seplos_ble_shadow/status", b"online")
                assert all(k.startswith("seplos_ble_shadow/") for k in peer.messages)
                stack=json.loads(peer.messages["seplos_ble_shadow/stack/state"])
                assert stack["packs_reporting"]==4 and stack["soc"]==85
                check_timestamp(stack["oldest_block_at"])
            elif app == "seplos":
                check_battery(peer, master)
            else:
                check_logger(peer)
        finally:
            proc.terminate()
            if proc.poll() is None:
                base = {"seplos_ble": "seplos_ble_shadow", "seplos": "seplos", "elinter": "sunsynk"}[app]
                peer.wait(base + "/status", b"offline")
            assert proc.wait(timeout=5) == 0, "Unclean shutdown"
    print(app, "OK")


if __name__ == "__main__":
    main(sys.argv[1])
