import unittest
from pathlib import Path
import yaml
from src.watchdog import evaluate_probes


class TestWatchdog(unittest.TestCase):
    def test_degraded_triggers_dry_run_by_default(self) -> None:
        res = evaluate_probes([{"name": "loki", "healthy": True}, {"name": "k3s", "healthy": False}])
        self.assertFalse(res["healthy"])
        self.assertEqual(res["degraded"], ["k3s"])
        self.assertEqual(res["action"], "dry_run_log")

    def test_vector_pipeline_yaml_valid(self) -> None:
        cfg = yaml.safe_load(Path("deploy/vector/vector.yaml").read_text(encoding="utf-8"))
        self.assertIn("normalize_and_redact", cfg["transforms"])
        self.assertEqual(cfg["sinks"]["loki_central"]["type"], "loki")


if __name__ == "__main__":
    unittest.main()
