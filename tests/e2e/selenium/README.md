# Selenium End-to-End Suite

This directory contains the existing Python-based Selenium tests migrated into CI. Tests rely on Chrome/Chromedriver and can run locally or inside GitLab runners.

## Running Locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
TARGET_URL=http://localhost:8080 pytest --base-url http://localhost:8080 -m smoke
```

Artifacts generated:
- `e2e-report.xml` – JUnit results ingested by GitLab.
- `e2e-report.html` – Human-friendly report archived by the pipeline.
