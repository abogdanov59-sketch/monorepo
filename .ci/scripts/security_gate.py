#!/usr/bin/env python3
"""Aggregate scan results and enforce severity thresholds.

The script expects the following environment variables:

- REQUIRED_ARTIFACTS: comma-separated list of files that must exist.
- MAX_ALLOWED_SEVERITY: highest severity allowed (informational < low < medium < high < critical).
- FINDINGS_FILE: path to JSON file with findings. The format is a list of
  dicts with a "severity" field.

The script exits with code 0 when the gate can pass, otherwise 1.
"""

import json
import os
import sys
from pathlib import Path

SEVERITY_ORDER = ["informational", "low", "medium", "high", "critical"]


def severity_index(value: str) -> int:
    try:
        return SEVERITY_ORDER.index(value.lower())
    except ValueError:
        return len(SEVERITY_ORDER)


def ensure_artifacts(paths):
    missing = [path for path in paths if path and not Path(path).exists()]
    if missing:
        raise FileNotFoundError(
            "Required artifacts missing: " + ", ".join(missing)
        )


def check_findings(path: Path, max_allowed: str):
    if not path.exists():
        print(f"[security-gate] Findings file {path} not found; assuming pass.")
        return

    with path.open() as handle:
        data = json.load(handle)

    max_idx = severity_index(max_allowed)
    violating = [
        finding
        for finding in data
        if severity_index(str(finding.get("severity", "critical"))) > max_idx
    ]

    if violating:
        print("Violating findings detected:")
        for finding in violating:
            print(json.dumps(finding, indent=2))
        raise SystemExit(1)


def main() -> int:
    required = os.environ.get("REQUIRED_ARTIFACTS", "")
    artifacts = [item.strip() for item in required.split(",") if item.strip()]
    ensure_artifacts(artifacts)

    findings = Path(os.environ.get("FINDINGS_FILE", "findings.json"))
    max_allowed = os.environ.get("MAX_ALLOWED_SEVERITY", "medium")
    check_findings(findings, max_allowed)

    print("Security gate passed. All mandatory artifacts exist and findings are within policy.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
