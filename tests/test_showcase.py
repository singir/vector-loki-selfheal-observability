import unittest
from pathlib import Path
import yaml
from src.watchdog import classify_severity, evaluate_probes


class TestWatchdog(unittest.TestCase):
    def test_degraded_triggers_dry_run_by_default(self) -> None:
        res = evaluate_probes([{"name": "loki", "healthy": True}, {"name": "k3s", "healthy": False}])
        self.assertFalse(res["healthy"])
        self.assertEqual(res["severity"], "warning")
        self.assertEqual(res["action"], "dry_run_log")
        self.assertEqual(classify_severity(2), "critical")

    def test_vector_and_cronjob_yaml_valid(self) -> None:
        cfg = yaml.safe_load(Path("deploy/vector/vector.yaml").read_text(encoding="utf-8"))
        self.assertIn("normalize_and_redact", cfg["transforms"])
        cj = yaml.safe_load(Path("deploy/k8s-watchdog-cronjob.yaml").read_text(encoding="utf-8"))
        self.assertEqual(cj["kind"], "CronJob")


if __name__ == "__main__":
    unittest.main()
