"""Offline checks for the scan screen."""
import sys
import unittest
from unittest.mock import patch

from sync import ROOT

with patch.object(sys, "path", [str(ROOT / "seplos_ble"), *sys.path]):
    import setup_ui


class SetupTests(unittest.TestCase):
    def test_escape_untrusted_names_and_disable_duplicates(self):
        page = setup_ui.page([('"><script>alert(1)</script>', 1), ('duplicate', 2)])
        self.assertNotIn("<script>alert", page)
        self.assertIn("Duplicate name", page)
        self.assertEqual(page.count("Copy name"), 1)

    def test_scan_while_configured(self):
        self.assertIn("Scan nearby devices", setup_ui.page(configured=True))
        self.assertIn("No matching", setup_ui.page([], configured=True))
        self.assertIn("Scan failed", setup_ui.page(error=True))

    def test_only_ingress(self):
        from unittest.mock import Mock
        handler = Mock(client_address=("192.0.2.1", 99))
        setup_ui.Handler.respond(handler, True)
        handler.send_error.assert_called_once_with(403)
