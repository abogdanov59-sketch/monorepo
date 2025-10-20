# GitLab Configuration Guide

1. **Runners**
   - Register Linux runners with Docker executor and enable privileged mode for build stages.
   - Tag runners (`dind`, `security`) to route jobs via `tags:` blocks when scaling.
2. **Project Settings**
   - Enable merge request approvals with code owner enforcement.
   - Require signed commits and branch pipeline status.
   - Protect `dev`, `test`, `staging`, and `prod` environments with approval rules.
3. **CI/CD Variables**
   - `DOCKER_REGISTRY`, `KUBE_CONTEXT`, `KUBE_NAMESPACE_*`, `COSIGN_PRIVATE_KEY`, `COSIGN_PASSWORD` (masked, protected).
   - `REVIEW_TTL_HOURS` controls ephemeral namespace TTL.
4. **Compliance**
   - Enable `pipelines must succeed` on protected branches.
   - Configure audit event streaming to the corporate SIEM endpoint.
5. **Integrations**
   - Connect change management system for release approvals (e.g., ServiceNow).
   - Configure Slack/MS Teams notifications for pipeline status changes.
6. **QA Automation**
   - Provide Selenium grid credentials via CI variables when using remote browsers.
   - Ensure GitLab Pages is enabled for artifact preview if desired.
