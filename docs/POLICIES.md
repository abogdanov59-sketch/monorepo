# Security and Compliance Policies

## Severity Thresholds
- Vulnerabilities rated **High** or **Critical** fail pipelines on all branches.
- Medium findings fail on protected branches (`test`, `release/*`, `master`) unless risk accepted with documented issue.
- Low and Informational findings are logged for triage.

## Secrets Management
- All secrets stored as masked GitLab CI variables or injected via external secret managers (e.g., HashiCorp Vault).
- Repository never stores plaintext secrets; pre-commit hooks run `gitleaks protect` locally.

## Branch Protection
- `master`, `release/*`, and `test` require merge requests, two approvals, and passing pipelines.
- `develop` requires at least one approval from owning squad and passing pipelines.
- Force pushes disabled on protected branches.

## Deployment Gates
- `feature/*`: deploys to ephemeral namespaces with auto teardown after 48h.
- `develop`: automatically deploys to `dev` environment upon passing integration tests.
- `test`: manual approval required from QA lead before deploy; triggers E2E Selenium and ZAP full scan.
- `release/*`: security gate must pass; approvals from Platform and Security leads.
- `master`: production deploy requires change ticket reference, cosign signature verification, and post-deploy smoke tests.

## Audit and Retention
- CI artifacts retained for 1 year by default; SBOMs and attestation logs stored in object storage with immutability.
- Compliance summary generated per pipeline and stored in `compliance-summary.md` artifact.
- GitLab audit events exported weekly to SIEM.

## Coding Standards
- PHP adheres to PSR-12; ESLint extends `eslint:recommended` and `@vue/eslint-config-typescript`.
- Docker images must run as non-root, declare labels, and pin base images.
- Helm charts enforce resource requests/limits and disallow privileged containers via OPA policies.

## Standards Mapping
- **NIST SSDF**: Practices cover `PO.1` (governance), `PW.4` (security testing), `RV.1` (vulnerability management), and `PS.3` (defect response) via automated gates and audit retention.
- **OWASP SAMM**: Pipeline automation supports `Implementation > Security Testing` maturity level 2 with automated SAST/DAST, and `Operations > Incident Management` through retained artifacts and audit logs.
