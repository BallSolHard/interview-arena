# Challenge 3 — Harden a GitHub Actions Pipeline

**Skills:** CI/CD, DevSecOps · **Time:** 20–40 min · **Difficulty:** ⭐⭐

A deployment pipeline ([`insecure-deploy.yml`](insecure-deploy.yml)) works but is risky.
Review it like a security engineer and make it safe.

## 🧭 New to CI/CD? The 5 problems in plain English
1. **Deploys on every branch** (`branches: ["*"]`) — *any* push, even an experiment, deploys to prod.
2. **`actions/checkout@main`** — pins to a moving target; a bad update runs in your pipeline. Pin to a version/SHA.
3. **Long-lived AWS keys in secrets** — static credentials that can leak. Use **OIDC** (a short-lived role) instead.
4. **`terraform apply -auto-approve` with no review** — no plan, no human gate before changing prod.
5. **No security scans** — no secret/dependency/IaC scanning before deploy.

New terms? See [GLOSSARY.md](../../GLOSSARY.md).

## Step by step
```bash
cd challenges/03-github-actions-security
cp insecure-deploy.yml deploy.yml     # edit this copy
# ...fix the 5 issues...
../../scripts/verify.sh 03            # checklist (+ yamllint if installed)
```

## What "done" looks like
- [ ] Only deploys from `main` (or on tags / manual `workflow_dispatch`).
- [ ] Actions pinned to a version or commit SHA (not `@main`).
- [ ] Uses OIDC + `aws-actions/configure-aws-credentials` with `role-to-assume` — **no** access keys.
- [ ] `permissions:` block with least privilege (`id-token: write`, `contents: read`).
- [ ] Runs `terraform plan` and/or requires an environment approval before `apply`.
- [ ] You can explain why each change reduces risk.

Compare with [`SOLUTION.md`](SOLUTION.md) and [`solution/deploy.yml`](solution/deploy.yml).
