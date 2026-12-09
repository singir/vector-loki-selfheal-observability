"""Dry-run-gated health evaluator for fleet services."""

from typing import Dict, List


def evaluate_probes(probes: List[Dict[str, object]], dry_run: bool = True) -> Dict[str, object]:
    degraded = [p["name"] for p in probes if not p.get("healthy", False)]
    return {
        "healthy": len(degraded) == 0,
        "degraded": degraded,
        "action": "dry_run_log" if dry_run else "trigger_remediation",
    }
