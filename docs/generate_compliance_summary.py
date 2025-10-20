#!/usr/bin/env python3
"""Generate a compliance summary artifact aggregating security gates."""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

ARTIFACTS = {
    "Semgrep": Path("semgrep.sarif"),
    "Trivy Filesystem": Path("trivy-fs.json"),
    "Trivy Image": Path("trivy-image.json"),
    "SBOM": Path("sbom-cyclonedx.json"),
    "OWASP ZAP": Path("zap-report.json"),
}


def render_table() -> str:
    rows = ["| Tool | Artifact Present |", "| --- | --- |"]
    for tool, artifact in ARTIFACTS.items():
        rows.append(f"| {tool} | {'✅' if artifact.exists() else '⚠️ Missing'} |")
    return "\n".join(rows)


def extract_findings() -> str:
    findings = Path("findings.json")
    if not findings.exists():
        return "No consolidated findings available."
    data = json.loads(findings.read_text())
    return "\n".join([f"- {item.get('severity', 'UNKNOWN')}: {item.get('summary', 'n/a')}" for item in data])


def main() -> None:
    timestamp = dt.datetime.utcnow().isoformat()
    content = [
        "# Compliance Summary",
        "",
        f"Generated at: {timestamp} UTC",
        "",
        "## Required Artifacts",
        render_table(),
        "",
        "## Consolidated Security Findings",
        extract_findings(),
    ]
    Path("compliance-summary.md").write_text("\n".join(content))


if __name__ == "__main__":
    main()
