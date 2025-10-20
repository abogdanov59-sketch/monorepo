# JS Service Bar

Sample Vue.js + TypeScript service illustrating the front-end DevSecOps pipeline.

## Pipeline Stages

| Stage | Tools | Description |
| --- | --- | --- |
| `lint` | ESLint, Prettier, TypeScript | Ensures style, formatting, and type safety. |
| `unit_test` | Jest + @vue/test-utils | Executes component tests with coverage. |
| `build` | Vite | Produces production assets for NGINX container. |
| `sast` | Semgrep | Scans for JavaScript/TypeScript security issues. |
| `secret_scan` | Gitleaks | Detects embedded secrets. |
| `sca_dependencies` | Trivy FS | Scans `package-lock.json` for vulnerable dependencies. |
| `container_scan` | Trivy Image | Checks built container for OS/package CVEs. |
| `iac_scan` | Checkov | Validates Helm/Dockerfile practices. |
| `policy_check` | Conftest | Enforces Kubernetes security controls. |
| `sbom` | Syft | Outputs CycloneDX SBOM. |
| `sign_and_attest` | Cosign | Signs image + attaches SBOM attestation. |
| `integration_test` | Playwright placeholder | Extendable for API smoke tests. |
| `e2e_test` | Selenium suite | Runs shared Selenium tests. |
| `dast` | OWASP ZAP | Baseline scan of deployed site. |

## Local Commands

```bash
npm ci
npm run lint
npm run typecheck
npm test
npm run build
```

Run development server:

```bash
npm run dev
```

## Security Gates

- High/Critical vulnerabilities block merges on protected branches.
- SBOM and Cosign signatures required before staging/production deploys.
- ZAP findings above Medium severity require documented exceptions.
