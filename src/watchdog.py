"""Dry-run-gated health evaluator and severity classifier for fleet services."""

from __future__ import annotations

import argparse
import json
import sys
from typing import Dict, List


def classify_severity(degraded_count: int) -> str:
    if degraded_count == 0:
        return "healthy"
    if degraded_count == 1:
        return "warning"
    return "critical"


def evaluate_probes(probes: List[Dict[str, object]], dry_run: bool = True) -> Dict[str, object]:
    degraded = [str(p["name"]) for p in probes if not p.get("healthy", False)]
    if not degraded:
        action = "none"
    else:
        action = "dry_run_log" if dry_run else "trigger_remediation"
    return {
        "healthy": len(degraded) == 0,
        "severity": classify_severity(len(degraded)),
        "degraded": degraded,
        "action": action,
    }


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Evaluate fleet service probes.")
    parser.add_argument("--execute", action="store_true", help="Disable dry-run mode.")
    parser.add_argument("--probes-json", default='[{"name":"loki","healthy":true}]', help="JSON probe list.")
    args = parser.parse_args(argv)
    probes = json.loads(args.probes_json)
    result = evaluate_probes(probes, dry_run=not args.execute)
    print(json.dumps(result))
    return 0 if result["healthy"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
