import unittest
from pathlib import Path
import yaml

from src.watchdog import classify_severity, evaluate_probes, main


class TestWatchdog(unittest.TestCase):
    def test_healthy_returns_action_none(self) -> None:
        probes = [{"name": "loki", "healthy": True}]
        self.assertEqual(evaluate_probes(probes, dry_run=True)["action"], "none")
        self.assertEqual(evaluate_probes(probes, dry_run=False)["action"], "none")
        self.assertEqual(classify_severity(0), "healthy")
        self.assertEqual(main(["--probes-json", '[{"name":"loki","healthy":true}]']), 0)

    def test_degraded_dry_run_and_live_and_cli(self) -> None:
        probes = [{"name": "loki", "healthy": False}, {"name": "vector", "healthy": True}]
        self.assertEqual(evaluate_probes(probes, dry_run=True)["action"], "dry_run_log")
        self.assertEqual(evaluate_probes(probes, dry_run=False)["action"], "trigger_remediation")
        self.assertEqual(classify_severity(1), "warning")
        self.assertEqual(classify_severity(2), "critical")
        self.assertEqual(main(["--probes-json", '[{"name":"loki","healthy":false}]']), 1)

    def test_cronjob_uses_versioned_image_and_hardening(self) -> None:
        cj = yaml.safe_load(Path("deploy/k8s-watchdog-cronjob.yaml").read_text(encoding="utf-8"))
        ps = cj["spec"]["jobTemplate"]["spec"]["template"]["spec"]
        self.assertTrue(ps["securityContext"]["runAsNonRoot"])
        c = ps["containers"][0]
        self.assertNotEqual(c["image"], "python:3.12-slim")
        self.assertIn(":v", c["image"])
        self.assertFalse(c["securityContext"]["allowPrivilegeEscalation"])
        self.assertIn("cpu", c["resources"]["limits"])


if __name__ == "__main__":
    unittest.main()
