"""Check repository presentation and schema coverage without Supervisor."""
import unittest

import yaml

from sync import ROOT


class StoreTests(unittest.TestCase):
    def test_app_pages(self):
        self.assertTrue(yaml.safe_load((ROOT / "repository.yaml").read_text())["name"])
        manifests = list(ROOT.glob("*/config.yaml"))
        self.assertEqual(len(manifests), 3)
        versions, slugs = set(), set()
        for path in manifests:
            app = path.parent
            with self.subTest(app=app.name):
                config = yaml.safe_load(path.read_text())
                translations = yaml.safe_load((app / "translations/en.yaml").read_text())
                self.assertEqual(set(config["schema"]), set(translations["configuration"]))
                self.assertEqual(set(config.get("ports", {})), set(translations.get("network", {})))
                for field in translations["configuration"].values():
                    self.assertTrue(field["name"] and field["description"])
                self.assertTrue(set(config["options"]) <= set(config["schema"]))
                self.assertEqual(set(config["arch"]), {"aarch64", "amd64"})
                self.assertNotIn(config["slug"], slugs)
                slugs.add(config["slug"])
                versions.add(config["version"])
                for name in ("README.md", "DOCS.md", "LICENSE", "Dockerfile"):
                    self.assertTrue((app / name).read_text().strip())
                changes = (app / "CHANGELOG.md").read_text().splitlines()
                self.assertEqual(next(line for line in changes if line.startswith("## ")),
                                 "## " + config["version"])
        self.assertEqual(len(versions), 1)
