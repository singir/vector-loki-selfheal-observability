"""Dry-run-gated health evaluator and severity classifier for fleet services."""

from typing import Dict, List


def classify_severity(degraded_count: int) -> str:
    if degraded_count == 0:
        return "healthy"
    if degraded_count == 1:
        return "warning"
    return "critical"


def evaluate_probes(probes: List[Dict[str, object]], dry_run: bool = True) -> Dict[str, object]:
    degraded = [str(p["name"]) for p in probes if not p.get("healthy", False)]
    return {
        "healthy": len(degraded) == 0,
        "severity": classify_severity(len(degraded)),
        "degraded": degraded,
        "action": "dry_run_log" if dry_run else "trigger_remediation",
    }
