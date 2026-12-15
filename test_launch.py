"""Exercise settings without a Supervisor, physical adapter or broker."""
import io
import json
import os
import unittest
from unittest.mock import patch

import yaml

import launch
from sync import ROOT


def defaults(name):
    return yaml.safe_load((ROOT / name / "config.yaml").read_text())["options"]


class LaunchTests(unittest.TestCase):
    def test_auto_and_manual_count(self):
        options = dict(defaults("seplos"), device="/dev/ttyUSB0", mqtt_host="broker")
        for count in ("auto", "4"):
            with self.subTest(count=count):
                env = launch.settings(dict(options, packs=count), "seplos_mqtt.py")
                self.assertEqual(env["SERIAL"], options["device"])
                self.assertEqual(env["PACKS"], count)
                self.assertNotIn("SUPERVISOR_TOKEN", env)

    def test_missing_device(self):
        with self.assertRaises(SystemExit):
            launch.settings(dict(defaults("seplos"), mqtt_host="broker"), "seplos_mqtt.py")

    @patch.dict(os.environ, SUPERVISOR_TOKEN="test")
    @patch("launch.urlopen")
    def test_supervisor(self, fetch):
        service = {"host": "core-mosquitto", "port": 1883, "username": "demo", "password": "test"}
        fetch.return_value = io.BytesIO(json.dumps({"data": service}).encode())
        env = launch.settings(defaults("elinter"), "elinter_local.py")
        request = fetch.call_args.args[0]
        self.assertEqual(request.full_url, "http://supervisor/services/mqtt")
        self.assertEqual(request.get_header("Authorization"), "Bearer test")
        self.assertEqual(env["MQTT_HOST"], "core-mosquitto")
        self.assertEqual(env["MQTT_PASS"], "test")
        self.assertEqual(env["LISTEN_PORTS"], "51100")
        self.assertEqual(env["KEEP_DAYS"], "0")
        self.assertNotIn("RELAY", env)
        self.assertNotIn("SUPERVISOR_TOKEN", env)

    @patch.dict(os.environ, SUPERVISOR_TOKEN="test")
    @patch("launch.urlopen")
    def test_tls_and_no_broker(self, fetch):
        for response in [b'{"data":{"host":"broker","port":8883,"ssl":true}}', b'{"data":null}', b'{}']:
            fetch.return_value = io.BytesIO(response)
            with self.assertRaises(SystemExit):
                launch.settings(defaults("elinter"), "elinter_local.py")

    def test_bad_time_zone(self):
        with self.assertRaises(SystemExit):
            launch.settings(dict(defaults("elinter"), time_zone="invalid", mqtt_host="broker"), "elinter_local.py")

class BluetoothTests(unittest.TestCase):
    def test_shadow_default(self):
        options = dict(defaults("seplos_ble"), device_name=" demo ", mqtt_host="broker")
        env = launch.settings(options, "bridge.py")
        self.assertEqual(env["MODE"], "shadow")
        self.assertEqual(env["SEPLOS_NAME"], "demo")
        self.assertNotIn("SERIAL", env)
        self.assertNotIn("SUPERVISOR_TOKEN", env)

    def test_setup_mode(self):
        options = dict(defaults("seplos_ble"), mqtt_host="broker")
        env = launch.settings(options, "bridge.py")
        self.assertEqual(env["SEPLOS_NAME"], "")
        self.assertEqual(env["HA_PICKER"], "1")
