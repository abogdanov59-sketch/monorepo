# Monorepo DevSecOps Template

This repository provides a regulated-industry-ready GitLab CI/CD template for microservices written in PHP and Vue.js/TypeScript. It demonstrates how to orchestrate per-service pipelines, infrastructure-as-code validation, supply-chain security, and auditable deployment workflows.

## Repository Layout

```
/                     Root pipeline orchestrator and shared configs
├─ .gitlab-ci.yml     Parent pipeline orchestrator
├─ .gitlab/ci-templates/  Reusable CI job templates
├─ .ci/scripts/       Helper scripts for dynamic child pipelines and gates
├─ ansible/           Example Ansible role with Molecule tests
├─ helm/              Environment-agnostic Helm charts for services
├─ services/
│  ├─ php-service-foo/    Sample PHP microservice
│  └─ js-service-bar/     Sample Vue.js microservice
├─ tests/e2e/selenium/    Python Selenium suite integrated with CI
└─ docs/              Policies, tooling matrices, GitLab setup guidance
```

## Branching Strategy and Environments

The template assumes GitFlow (`feature/*`, `develop`, `test`, `release/*`, `master`). Branch-to-environment mapping:

| Branch | Environment | Deploy Stage | Notes |
| --- | --- | --- | --- |
| `feature/*` | Ephemeral review app | `deploy_dev` | Spins up temporary namespace, skips prod deploy, runs scans through `container_scan`. |
| `develop` | `dev` namespace | `deploy_dev` | Full pipeline up to integration tests; generates SBOM, signs images. |
| `test` | `test` namespace | `deploy_test` | Runs Selenium E2E and OWASP ZAP full scans; manual approval required. |
| `release/*` | `staging` | `deploy_staging` | Security gate enforced, approvals from Platform + Security. |
| `master` | `prod` | `deploy_prod` | Requires all artifacts signed, SBOM attached, manual change control approvals. |

## Pipeline Overview

Stages executed by the parent pipeline (with child pipelines inheriting the same ordering):

1. **prepare** – Generate dynamic child pipelines per impacted service.
2. **lint** – Shell scripts, Ansible, Helm, PHP, and JS linting.
3. **unit_test** – PHPUnit/Jest unit suites with coverage artifacts.
4. **build** – Docker images built using BuildKit with OCI-compliant labels.
5. **sast** – Semgrep scans produce SARIF artifacts.
6. **secret_scan** – Gitleaks enforces zero-tolerance for secrets.
7. **sca_dependencies** – Trivy/Grype scan dependency manifests.
8. **container_scan** – Trivy image scanning (fail on High/Critical).
9. **iac_scan** – Helm template rendering, kubeconform, Checkov coverage.
10. **policy_check** – OPA Conftest validates Kubernetes policies.
11. **sbom** – Syft generates CycloneDX SBOM attached to the pipeline.
12. **sign_and_attest** – Cosign signs images and SBOM attestations.
13. **integration_test** – Postgres/Kafka-backed smoke tests and Molecule runs.
14. **e2e_test** – Selenium suite executes against deployed review/test envs.
15. **dast** – OWASP ZAP baseline/full scans with HTML reports.
16. **package** – Helm chart packaging or artifact bundling.
17. **deploy_dev/test/staging/prod** – Progressive deployments with manual gates.
18. **post_deploy_verify** – Health checks and smoke tests executed against target namespace.
19. **security_gate** – Aggregates scan results using `.ci/scripts/security_gate.py`.
20. **compliance_report** – `docs/generate_compliance_summary.py` publishes audit-ready summary.

All security reports (SARIF, JUnit, HTML, JSON, SBOM) are archived for at least one year. The `compliance-summary.md` artifact consolidates tool versions and statuses for auditors.

## Toolchain and Policies

See [`docs/TOOLING_MATRIX.md`](docs/TOOLING_MATRIX.md) and [`docs/POLICIES.md`](docs/POLICIES.md) for detailed requirements, severity thresholds, and retention practices.

Highlights:
- Static analysis via PHPStan, Psalm (optional), ESLint, TypeScript, and Semgrep.
- Secrets scanning with Gitleaks and commit hooks.
- Dependency and container scanning via Trivy (filesystem + image) and Grype (optional extension).
- IaC enforcement with Helm lint, kubeconform, Checkov, and OPA Conftest.
- Supply-chain security using Syft (SBOM), Cosign (signing + attestations), and in-toto provenance hooks.
- DAST via OWASP ZAP baseline/full runs; thresholds configurable per environment.

## Running Pipelines Locally

1. Install Docker and Docker Compose or Podman.
2. Bootstrap tooling with:
   ```bash
   make bootstrap  # optional target to install pre-commit hooks
   docker run --rm -v "$PWD:/workspace" -w /workspace aquasec/trivy:0.45.1 version
   ```
3. Execute linting locally:
   ```bash
   composer install --working-dir services/php-service-foo
   composer run lint --working-dir services/php-service-foo
   npm install --prefix services/js-service-bar
   npm run lint --prefix services/js-service-bar
   ```
4. Run Selenium tests locally (requires Chrome/Chromedriver):
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r tests/e2e/selenium/requirements.txt
   TARGET_URL=http://localhost:8080 pytest tests/e2e/selenium -m smoke
   ```

## Onboarding a New Service

1. Copy the appropriate stack template (`services/php-service-foo` or `services/js-service-bar`).
2. Update the service-level `.gitlab-ci.yml` to include your service name and Docker image repository.
3. Define Helm values under `helm/charts/<service>` and register the chart in `helm/Chart.yaml`.
4. Add service ownership to CODEOWNERS to enforce approvals.
5. Update documentation with new endpoints and environment variables.

## Compliance and Approvals

- Configure GitLab branch protection and approvals following [`docs/GITLAB_SETUP.md`](docs/GITLAB_SETUP.md).
- Ensure Cosign public keys are distributed to deployment clusters for signature verification.
- Store SBOMs and attestation bundles in WORM storage for auditability.

## Runner Requirements

- Linux runners with Docker executor and privileged mode enabled for image builds and DinD.
- Dedicated runners with increased memory for security scanning stages (Semgrep, Trivy, ZAP).
- Access to Chrome/Chromedriver for Selenium jobs (installed dynamically in the template).
- Kubernetes and Helm credentials stored as protected CI variables for deploy stages.

## Existing QA Automation

The `tests/e2e/selenium` folder contains the existing Selenium suite integrated into CI. Pipeline jobs publish JUnit XML and HTML results, visible under GitLab's **Tests** and **Security** tabs for each pipeline.

## Support

Questions? Reach out to the Platform Engineering team or open an issue referencing the desired microservice directory.
