#!/usr/bin/env bash
set -euo pipefail

pytest tests/integration --junitxml=integration-report.xml --maxfail=1 --disable-warnings -q
