"""Translate Supervisor options into the same environment used by Docker Compose."""
import json
import os
from pathlib import Path
import stat
import sys
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def broker(options):
    if options.get("mqtt_host"):
        return {"host": options["mqtt_host"], "port": options["mqtt_port"],
                "username": options.get("mqtt_user"), "password": options.get("mqtt_password")}
    if options.get("mqtt_user") or options.get("mqtt_password"):
        raise SystemExit("Set an external MQTT host or remove external credentials.")
    request = Request("http://supervisor/services/mqtt",
                      headers={"Authorization": "Bearer " + os.environ["SUPERVISOR_TOKEN"]})
    try:
        with urlopen(request, timeout=10) as response:
            service = json.load(response)["data"]
        if not service.get("host") or not service.get("port"):
            raise ValueError
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        raise SystemExit("MQTT unavailable. Start the broker or configure an external host.") from None
    if service.get("ssl"):
        raise SystemExit("This reader requires a trusted local MQTT connection without TLS.")
    return service


def settings(options, script):
    if script == "bridge.py" and not (options.get("device_name") or "").strip():
        return {"HA_PICKER": "1", "SEPLOS_NAME": ""}
    mqtt = broker(options)
    env = {"MQTT_HOST": mqtt["host"], "MQTT_PORT": str(mqtt["port"]),
           "MQTT_USER": mqtt.get("username") or "", "MQTT_PASS": mqtt.get("password") or "",
           "STALE_AFTER": str(options["stale_after"])}
    if script == "seplos_mqtt.py":
        if not options.get("device"):
            raise SystemExit("Select the battery USB adapter first.")
        if options["publish_interval"] >= options["stale_after"]:
            raise SystemExit("The update interval must be shorter than the stale timeout.")
        env.update(SERIAL=options["device"], PACKS=str(options["packs"]),
                   PACK_MODEL=options["pack_model"], PUBLISH_INTERVAL=str(options["publish_interval"]))
    elif script == "bridge.py":
        target = (options.get("device_name") or "").strip()
        env.update(HA_PICKER="1", SEPLOS_NAME=target, MODE=options["mode"], PACKS=str(options["packs"]),
                   PACK_MODEL=options["pack_model"], PUBLISH_INTERVAL=str(options["publish_interval"]))
    elif script == "elinter_local.py":
        try:
            ZoneInfo(options["time_zone"])
        except (ZoneInfoNotFoundError, ValueError):
            raise SystemExit("Choose a valid IANA time zone.") from None
        env.update(TIME_ZONE=options["time_zone"], LISTEN_PORTS="51100", KEEP_DAYS=str(options["keep_days"]),
                   INVERTER_MODEL=options["inverter_model"], DATA_DIR="/data/telemetry")
    else:
        raise SystemExit("Unknown service")
    return env


def main(script):
    # With Compose the existing environment and device mapping are already set.
    if "SUPERVISOR_TOKEN" in os.environ:
        env = settings(json.loads(Path("/data/options.json").read_text()), script)
        env["PATH"] = os.environ["PATH"]
        gid = 65534
        if "SERIAL" in env:
            device = os.stat(env["SERIAL"])
            if not stat.S_ISCHR(device.st_mode):
                raise SystemExit("Select a serial device.")
            gid = device.st_gid
        elif int(env.get("KEEP_DAYS", "0")) > 0:
            directory = Path(env["DATA_DIR"])
            directory.mkdir(mode=0o700, exist_ok=True)
            os.chown(directory, 65534, gid, follow_symlinks=False)
        os.setgroups([])
        os.setgid(gid)
        os.setuid(65534)
    else:
        if os.getuid() == 0:
            raise SystemExit("Use the included Compose file or start through Supervisor.")
        env = os.environ
    os.execve(sys.executable, [sys.executable, "-u", "/app/" + script], env)


if __name__ == "__main__":
    main(sys.argv[1])
