# Challenge 3 — Solution & Reasoning

Corrected file: [`solution/deploy.yml`](solution/deploy.yml). Practice saying the "why" out loud.

| # | Problem | Risk | Fix | One-liner to say |
|---|---------|------|-----|------------------|
| 1 | `branches: ["*"]` | Any push to any branch deploys to prod | Trigger only on `main` (+ `workflow_dispatch`) | *"Production should only deploy from main, not from every feature branch."* |
| 2 | `actions/checkout@main` | A moving tag can pull in malicious code | Pin to `@v4` or a full commit SHA | *"I pin third-party actions so an upstream change can't silently run in our pipeline."* |
| 3 | Long-lived AWS keys in secrets | Static credentials can leak and don't expire | OIDC: assume a scoped IAM role via `configure-aws-credentials` | *"I replaced stored access keys with OIDC, so the pipeline gets short-lived, auto-rotating credentials and there's no secret to leak."* |
| 4 | `apply -auto-approve`, no plan | Unreviewed changes hit prod | `terraform plan` first + `environment: production` approval | *"I added a plan step and a protected environment so changes are reviewed before they touch prod."* |
| 5 | No security scanning | Secrets/vulns ship to prod | Add secret scan (and ideally dependency + IaC scans) | *"I added security scanning to catch secrets and misconfigurations before deploy — shift left."* |

**Bonus depth:** add a `permissions:` block (least-privilege `GITHUB_TOKEN`), restrict the IAM
role's trust policy to this repo + the `main` ref, and add `tfsec`/`checkov` for IaC scanning.

## How it's scored
- **Weak:** "remove the keys." **Strong:** names OIDC, pinning, plan-before-apply, and environment
  gates — and explains the *attacker's path* each one closes.
