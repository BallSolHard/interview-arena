# Section 6: CI/CD and DevOps

Pipelines, automation, and infrastructure as code — the day-to-day of a DevOps role. Challenge 3 in this repo is a hands-on version of these ideas.

### What is CI/CD?
**Continuous Integration**: developers merge code frequently and every change is automatically built and tested. **Continuous Delivery/Deployment**: those validated changes are automatically packaged and released to environments. Together they make releases small, frequent, and low-risk.

### What should a good CI/CD pipeline include?
Source trigger → build → automated **tests** (unit/integration) → **security scans** (secrets, dependencies, IaC, container image) → artifact build/publish → deploy to staging → approval/automated gate → deploy to prod → post-deploy verification, with the ability to **roll back**. Fast feedback and least-privilege deploy credentials throughout.

### What is the difference between continuous delivery and continuous deployment?
**Continuous Delivery** keeps every change *ready* to release but requires a **manual approval** to push to production. **Continuous Deployment** removes that gate — every change that passes the pipeline goes to prod **automatically**.

### What happens after a developer pushes code to GitHub?
A webhook triggers the CI pipeline: it checks out the code, builds it, runs tests and security scans, and (on success) produces an artifact. Depending on the branch and rules, it may deploy automatically or wait for review/approval. Failures notify the team and block the merge/deploy.

### What is a build artifact?
The packaged, deployable output of a build — e.g. a compiled binary, a JAR, a zip, or a Docker image. It's built **once** and promoted unchanged through environments so what you tested is exactly what you ship.

### Why should you run tests before deployment?
To catch bugs and regressions **before** they reach users, when they're cheapest to fix. Tests are the safety net that lets you deploy frequently and confidently, and they're a gate that stops broken code from being promoted.

### What security checks should be included in a pipeline?
**Secret scanning** (no credentials in code), **dependency/SCA scanning** (known CVEs in libraries), **SAST** (code vulnerabilities), **IaC scanning** (e.g. tfsec/Checkov on Terraform), and **container image scanning**. Ideally policy gates that fail the build on high-severity findings ("shift left").

### What is secret scanning?
Automatically scanning code and commit history for accidentally committed secrets (API keys, passwords, tokens) so they can be blocked/revoked before they leak. Tools: GitHub secret scanning, gitleaks, trufflehog.

### What is dependency scanning?
Checking your third-party libraries against vulnerability databases (CVEs) to flag known-vulnerable versions, so you can patch before an attacker exploits them. Tools: Dependabot, Snyk, `npm audit`, OWASP Dependency-Check (a.k.a. SCA).

### What is container image scanning?
Inspecting a Docker image's OS packages and app dependencies for known vulnerabilities (and sometimes misconfigurations/secrets) before it's deployed. Tools: Trivy, Amazon ECR scanning, Grype.

### What is a rollback?
Reverting to a previously known-good version when a deployment causes problems. Mechanisms include redeploying the prior artifact, switching traffic back (blue-green), or `terraform apply` of the last good state. Fast, reliable rollback is a core safety property.

### What is the difference between blue-green and canary deployment?
**Blue-green**: run two full environments and switch *all* traffic from old (blue) to new (green) at once — instant rollback by switching back. **Canary**: release to a *small percentage* of users first, watch metrics, then gradually ramp to 100%. Canary limits blast radius; blue-green gives clean cutover.

### What is infrastructure as code?
Defining and provisioning infrastructure through version-controlled code/config (instead of clicking in a console). It makes infrastructure **repeatable, reviewable, auditable, and automatable** — you can recreate an environment from the repo.

### What is Terraform?
An open-source IaC tool (HashiCorp) that provisions infrastructure across providers (AWS, etc.) using a declarative language (HCL). You describe the desired end state; Terraform computes and applies the changes to reach it. Challenge 1 in this repo uses Terraform.

### What is Terraform state?
A file Terraform uses to map your config to the real-world resources it manages, tracking metadata so it knows what to create/update/destroy. It should be stored **remotely** (e.g. S3 + DynamoDB lock or Terraform Cloud), encrypted, and never committed to git — it can contain secrets.

### What is configuration drift?
When the real infrastructure no longer matches the code — usually because someone changed it manually in the console. `terraform plan` detects drift; the fix is to reconcile (import/re-apply) and prevent manual changes via access controls.

### Why should infrastructure changes go through code review?
Infra mistakes (an open security group, a deleted database) can be catastrophic and hard to undo. Review via pull requests + `terraform plan` output catches errors, spreads knowledge, enforces standards, and creates an audit trail — same discipline as application code.

### How would you safely deploy to production?
Small, incremental changes; tested in staging first; automated pipeline with security gates; progressive rollout (canary/blue-green); monitoring and alarms watching the rollout; an automatic or one-click **rollback**; and a change record. Never deploy untested code straight to prod by hand.

### How would you give a CI/CD pipeline permission to deploy to AWS?
Use **OIDC federation**: the CI provider (e.g. GitHub Actions) assumes a scoped IAM **role** via short-lived tokens — **no long-lived access keys** stored as secrets. Scope the role to least privilege and restrict the trust policy to the specific repo/branch/environment.

### How would you prevent developers from deploying directly from their laptops?
Make the **pipeline the only path to production**: restrict prod-deploy IAM permissions to the CI role only, protect prod branches/environments with required reviews and approvals, and don't grant humans direct prod write access (break-glass role for emergencies, audited via CloudTrail).
