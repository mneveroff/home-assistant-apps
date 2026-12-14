"""BLE bridge contract tests. Run in the image or against a local virtualenv."""

import asyncio
import json
import os
import struct
import sys
import time
import unittest
from contextlib import asynccontextmanager
from unittest.mock import Mock, patch

sys.path.insert(0, "/app" if os.path.exists("/app/bridge.py") else "seplos_ble")
import bridge as b


def sample():
    cells = struct.pack(">26H", 3320, *([3319] * 15), *([3031] * 10))
    status = struct.pack(
        ">Hh15H",
        5310,
        -200,
        8500,
        10000,
        0,
        850,
        1000,
        2,
        3319,
        3031,
        3320,
        3319,
        3031,
        3031,
        0,
        80,
        80,
    )
    flags = bytearray(18)
    flags[6] = 8
    flags[8] = 1
    flags[15] = 3
    return (
        time.time(),
        {"pack_count": 4},
        {n: (status, cells, bytes(flags)) for n in range(1, 5)},
    )


class Contract(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.enterContext(patch.dict(os.environ, SEPLOS_NAME="demo"))
        self.enterContext(patch.object(b.wired, "PACKS", 4))
        self.bridge = b.Bridge("shadow")
        self.bridge.client = Mock()
        self.bridge.rediscover.set()

    def test_shadow(self):
        self.bridge.emit(sample())
        calls = self.bridge.client.publish.call_args_list
        for call in calls:
            self.assertTrue(call.args[0].startswith("seplos_ble_shadow/"))
            self.assertFalse(call.kwargs["retain"])
        data = {c.args[0]: c.args[1] for c in calls}
        p = json.loads(data["seplos_ble_shadow/pack4/state"])
        self.assertEqual(p["balancing_cells"], [4])
        self.assertEqual(p["current"], -2)
        self.assertEqual(len(p["cells"]), 16)
        self.assertEqual(
            json.loads(data["seplos_ble_shadow/stack/state"])["packs_reporting"], 4
        )

    def test_primary(self):
        reader = b.Bridge("primary")
        reader.client = Mock()
        reader.rediscover.set()
        reader.emit(sample())
        calls = reader.client.publish.call_args_list
        configs = {
            c.args[0]: json.loads(c.args[1])
            for c in calls
            if c.args[0].startswith("homeassistant/")
        }
        expected = dict(b.wired.disc_payloads(range(1, 5)))
        self.assertEqual(configs.keys(), expected.keys())
        for k, v in expected.items():
            self.assertEqual(configs[k]["unique_id"], v["unique_id"])
            self.assertEqual(
                configs[k]["device"]["identifiers"], v["device"]["identifiers"]
            )
            self.assertEqual(configs[k]["state_topic"], v["state_topic"])
        self.assertEqual(calls[-1].args, ("seplos/status", "online"))

    def test_incomplete(self):
        s = sample()
        del s[2][2]
        with self.assertRaises(ValueError):
            self.bridge.emit(s)
        self.bridge.client.publish.assert_not_called()
        with patch.object(b.wired, "PACKS", None), self.assertRaises(SystemExit):
            b.Bridge("primary")

    async def test_stale_and_recovery(self):
        self.bridge.emit(sample())
        self.bridge.last_good -= b.wired.STALE + 1
        task = asyncio.create_task(self.bridge.watchdog())
        await asyncio.sleep(1.2)
        task.cancel()
        await asyncio.gather(task, return_exceptions=True)
        self.assertTrue(self.bridge.offline)
        self.assertEqual(
            self.bridge.client.publish.call_args.args,
            ("seplos_ble_shadow/status", "offline"),
        )
        self.bridge.emit(sample())
        self.assertFalse(self.bridge.offline)

    async def test_reconnect(self):
        seen = asyncio.Event()
        attempts = []

        @asynccontextmanager
        async def fake():
            attempts.append(1)
            if len(attempts) == 1:
                raise ConnectionError

            async def collect():
                seen.set()
                return sample()

            yield collect

        with patch.object(b.ble, "connection", fake):
            task = asyncio.create_task(self.bridge.poll())
            await asyncio.wait_for(seen.wait(), 5)
            task.cancel()
            await asyncio.gather(task, return_exceptions=True)
        self.assertEqual(len(attempts), 2)
        self.assertFalse(self.bridge.offline)


if __name__ == "__main__":
    unittest.main()
