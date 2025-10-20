# PHP Service Foo

This sample PHP microservice demonstrates how the DevSecOps pipeline operates for PHP-based workloads.

## Pipeline Stages

| Stage | Tools | Notes |
| --- | --- | --- |
| `lint` | `composer validate`, PHPStan, PHPCS, Hadolint | Enforces PSR-12 and static analysis. |
| `unit_test` | PHPUnit | Generates JUnit and coverage artifacts. |
| `build` | Docker + BuildKit | Builds non-root PHP image with OCI labels. |
| `sast` | Semgrep | Uses `.semgrep.yml` with PHP rules. |
| `secret_scan` | Gitleaks | Fails on high-confidence secrets. |
| `sca_dependencies` | Trivy FS | Scans `composer.lock` for CVEs. |
| `container_scan` | Trivy Image | Fails on High/Critical vulnerabilities. |
| `iac_scan` | Checkov | Validates Dockerfile and Helm chart. |
| `policy_check` | Conftest | Ensures Kubernetes deployments run as non-root. |
| `sbom` | Syft | Generates CycloneDX SBOM. |
| `sign_and_attest` | Cosign | Signs image and SBOM attestation. |
| `integration_test` | Custom PHP smoke tests with Postgres service | Example harness provided in `.ci/scripts`. |
| `deploy_*` | Helm | Deploys to appropriate namespace per branch. |
| `security_gate` | `.ci/scripts/security_gate.py` | Aggregates scan results. |

## Local Development

```bash
composer install
composer run lint
composer run test
```

To build and run the container locally:

```bash
docker build -t php-service-foo:dev .
docker run --rm -p 8080:8080 php-service-foo:dev
```

## Reports and Artifacts

- PHPUnit: `junit.xml`, `coverage/`
- Semgrep: `semgrep.sarif`
- Trivy: `trivy-fs.json`, `trivy-image.json`
- SBOM: `sbom-cyclonedx.json`
- Deployment manifest: stored in Helm release history

## Security Gates

- Pipeline fails on High/Critical vulnerabilities and on missing SBOM or signature artifacts.
- Manual approval required before promoting to `staging` or `prod`.
