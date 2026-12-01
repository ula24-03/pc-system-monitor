from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import patch

from app import app
from metrics import collect_stats


class MonitorTests(TestCase):
    def test_snapshot_uses_gibibytes(self):
        gib = 1024**3
        memory = SimpleNamespace(total=8*gib, used=2*gib, percent=25)
        disk = SimpleNamespace(total=10*gib, free=4*gib, percent=60)
        with patch("metrics.psutil.virtual_memory", return_value=memory), \
             patch("metrics.psutil.disk_usage", return_value=disk), \
             patch("metrics.psutil.cpu_percent", return_value=12):
            data = collect_stats()
        self.assertEqual((data["ram_total"], data["ram_used"]), (8, 2))
        self.assertEqual((data["disk_total"], data["disk_free"]), (10, 4))
        self.assertEqual(data["cpu"], 12)

    def test_api_returns_fresh_snapshot(self):
        with patch("app.collect_stats", return_value={"cpu": 28}):
            response = app.test_client().get("/api/stats")
        self.assertEqual(response.json, {"cpu": 28})
        self.assertTrue(response.cache_control.no_store)

    def test_dashboard_has_sampling_control(self):
        self.assertIn(b"Pause sampling", app.test_client().get("/").data)
