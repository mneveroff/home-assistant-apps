"""Seplos V3 BLE to MQTT. Shadow never writes to discovery or wired topics."""

import asyncio
import json
import logging
import os
import signal
import threading
import time

import seplos_mqtt as wired

import seplos_ble as ble

mqtt = wired.mqtt


def validate(mode):
    if mode not in ("primary", "shadow") or not os.getenv("SEPLOS_NAME", "").strip():
        raise SystemExit("Select a mode and supply the exact Bluetooth name.")
    if mode == "primary" and wired.PACKS is None:
        raise SystemExit("Select a fixed pack count for primary mode.")
    if not (
        10 <= wired.PUB_EVERY <= 300
        and max(30, wired.PUB_EVERY * 2, (wired.PACKS or 16) * 2) <= wired.STALE <= 3600
    ):
        raise SystemExit(
            "Use a 10–300 s interval and a timeout of at least twice the interval (minimum 32 s for auto)."
        )


def convert(sample, expected):
    started, meta, blocks = sample
    count = meta["pack_count"]
    if (expected and count != expected) or set(blocks) != set(range(1, count + 1)):
        raise ValueError("Unexpected pack count")
    states = {}
    for i, (status, cells, flags) in blocks.items():
        if (len(status), len(cells), len(flags)) != (34, 52, 18):
            raise ValueError("Incomplete BLE snapshot")
        decoded = {}
        # BLE returns registers 0..16. USB includes an unused trailing word.
        for fn, body in [(4, status + bytes(2)), (4, cells), (1, flags)]:
            wired.decode(decoded, bytes([i, fn, len(body)]) + body, started)
        state = wired.pack_state(decoded[i], time.time())
        if state is None:
            raise TimeoutError("Expired snapshot")
        states[i] = state
    stack = wired.stack_state(states)
    stack["bms"] = meta
    return states, stack


class Bridge:
    def __init__(self, mode):
        validate(mode)
        self.primary = mode == "primary"
        self.base = wired.BASE if self.primary else "seplos_ble_shadow"
        self.expected = wired.PACKS
        self.client = mqtt.Client(
            mqtt.CallbackAPIVersion.VERSION2, client_id="seplos-ble-" + mode
        )
        if wired.MQTT_USER:
            self.client.username_pw_set(wired.MQTT_USER, wired.MQTT_PASS)
        self.client.will_set(
            self.base + "/status", "offline", qos=1, retain=self.primary
        )
        self.client.on_connect = self.connected
        self.client.on_message = self.birth
        self.rediscover = threading.Event()
        self.last_good = None
        self.offline = True

    def connected(self, c, userdata, flags, reason, properties):
        if reason.is_failure:
            wired.log("Broker rejected connection")
            return
        self.publish("status", "offline")
        if self.primary:
            c.subscribe(wired.DISC + "/status")
        self.rediscover.set()

    def birth(self, c, userdata, message):
        if message.payload == b"online":
            self.rediscover.set()

    def publish(self, path, payload):
        return self.client.publish(
            self.base + "/" + path, payload, qos=1, retain=self.primary
        )

    def emit(self, sample):
        states, stack = convert(sample, self.expected)
        self.expected = len(states)
        if not self.client.is_connected():
            return
        if self.rediscover.is_set():
            self.rediscover.clear()
            if self.primary:
                for topic, config in wired.disc_payloads(tuple(states)):
                    config["device"]["model"] = config["device"]["model"].replace(
                        "(passive link-bus tap)", "(Bluetooth)"
                    )
                    self.client.publish(topic, json.dumps(config), qos=1, retain=True)
        for i, state in states.items():
            self.publish(f"pack{i}/state", json.dumps(state))
            self.publish(f"pack{i}/availability", "online")
        self.publish("stack/state", json.dumps(stack))
        self.publish("stack/availability", "online")
        self.publish("status", "online")
        self.last_good = time.monotonic() - max(0, time.time() - sample[0])
        self.offline = False
        wired.log(
            "Fresh",
            self.base,
            "snapshot",
            len(states),
            "packs",
            stack["soc"],
            "%",
            stack["cell_delta_max_mv"],
            "mV",
        )

    async def watchdog(self):
        while True:
            await asyncio.sleep(1)
            if not self.offline and time.monotonic() - self.last_good >= wired.STALE:
                self.publish("status", "offline")
                self.offline = True
                wired.log("Stale readings, unavailable")

    async def poll(self):
        while not self.client.is_connected():
            await asyncio.sleep(0.2)
        delay = 3
        while True:
            try:
                async with ble.connection() as collect:
                    while True:
                        before = time.monotonic()
                        async with asyncio.timeout(wired.STALE):
                            self.emit(await collect())
                        delay = 3
                        await asyncio.sleep(
                            max(1, wired.PUB_EVERY - (time.monotonic() - before))
                        )
            except Exception as exc:  # noqa: BLE001 - backend error messages can contain IDs
                wired.log(
                    "Read failed", type(exc).__name__, "retry in", delay, "seconds"
                )
                await asyncio.sleep(delay)
                delay = min(30, delay * 2)

    async def run(self):
        stop = asyncio.Event()
        loop = asyncio.get_running_loop()
        for sig in (signal.SIGINT, signal.SIGTERM):
            loop.add_signal_handler(sig, stop.set)
        self.client.connect_async(wired.MQTT_HOST, wired.MQTT_PORT, keepalive=30)
        self.client.loop_start()
        tasks = [asyncio.create_task(self.poll()), asyncio.create_task(self.watchdog())]
        try:
            await stop.wait()
        finally:
            for task in tasks:
                task.cancel()
            if self.client.is_connected():
                self.publish("status", "offline").wait_for_publish(timeout=2)
            self.client.disconnect()
            self.client.loop_stop()
            await asyncio.gather(*tasks, return_exceptions=True)


if __name__ == "__main__":
    if os.getenv("HA_PICKER") == "1":
        import setup_ui
        setup_ui.start()
    logging.getLogger("bleak").setLevel(logging.CRITICAL)
    asyncio.run(Bridge(os.getenv("MODE", "shadow")).run())
