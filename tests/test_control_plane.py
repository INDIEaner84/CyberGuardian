import json
import os
import tempfile
import unittest
from pathlib import Path

from core.control_plane import ControlPlane


class ControlPlaneTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.plane = ControlPlane(Path(self.temp_dir.name) / "control-plane.json")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_seed_is_defensive_and_shared(self):
        state = self.plane.snapshot()
        self.assertEqual(state["schema"], "cyberguardian-control-plane-v1")
        self.assertTrue(state["settings"]["safe_mode"])
        self.assertTrue(state["settings"]["simulation_mode"])
        self.assertEqual(state["stats"]["total_agents"], 4)

    def test_plan_is_broadcast_and_persisted(self):
        plan = self.plane.create_plan("Evidence Relay", "Review a local fixture", "KAI", "high")
        state = self.plane.snapshot()
        self.assertIn(plan["id"], [item["id"] for item in state["plans"]])
        self.assertEqual(state["messages"][0]["to"], "ALL AGENTS")
        self.assertIn(plan["id"], state["messages"][0]["text"])

        reloaded = ControlPlane(Path(self.temp_dir.name) / "control-plane.json")
        self.assertEqual(reloaded.snapshot()["plans"][0]["title"], "Evidence Relay")

    def test_honeypot_signal_is_synthetic_and_creates_incident(self):
        pot = self.plane.create_honeypot("LAB-DECOY", "HTTP decoy", 8080)
        self.plane.toggle_honeypot(pot["id"], True)
        result = self.plane.simulate_signal(pot["id"], "198.51.100.9", "banner check", "low")
        self.assertTrue(result["signal"]["simulated"])
        self.assertEqual(result["signal"]["action"], "captured / no response")
        self.assertEqual(self.plane.snapshot()["stats"]["open_incidents"], 2)

    def test_vm_alert_review_migrates_old_entries_and_limits_history(self):
        alert = self.plane.record_vm_alert({"boot_id": "a" * 16, "run_id": "b" * 32,
                                            "seq": 1, "rule": "login-retries"})
        with self.plane._lock:
            self.plane._state["vm_alerts"][0].pop("status")
            self.plane._state["vm_alerts"][0].pop("reviews")
            self.plane._save()
        reviewed = self.plane.review_vm_alert(alert["id"], "erstes Review")
        self.assertEqual(reviewed["status"], "acknowledged")
        self.assertEqual(reviewed["run_id"], alert["run_id"])
        for index in range(15):
            self.plane.review_vm_alert(alert["id"], f"Notiz {index}")
        saved = ControlPlane(self.plane.store_path).snapshot()["vm_alerts"][0]
        self.assertEqual(len(saved["reviews"]), 12)
        self.assertEqual(saved["reviews"][-1]["note"], "Notiz 14")

    def test_state_file_is_private_and_atomic_temp_is_removed(self):
        self.plane.create_plan("Private state", "local test")
        if os.name == "posix":
            self.assertEqual(self.plane.store_path.stat().st_mode & 0o777, 0o600)
        self.assertEqual(list(self.plane.store_path.parent.glob(f".{self.plane.store_path.name}.*.tmp")), [])

    def test_invalid_port_is_rejected(self):
        with self.assertRaises(ValueError):
            self.plane.create_honeypot("BAD", "HTTP decoy", 70000)


if __name__ == "__main__":
    unittest.main()
