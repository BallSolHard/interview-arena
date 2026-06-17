# Challenge 1 — Solution & Reasoning

> Read this **after** you've attempted the fix. The corrected code is in
> [`solution/main.tf`](solution/main.tf). What matters in an interview is the *reasoning*
> below — practice saying it out loud.

There are **6 core issues** (plus 1 bonus). For each: the risk, the fix, and the one-liner
you'd say to an interviewer.

---

## 1. S3 bucket is public (`acl = "public-read"`) 🔴 Critical
- **Risk:** Anyone on the internet can read your production logs. Logs leak internal IPs,
  usernames, request paths, and sometimes secrets/tokens — a direct data breach and a
  reconnaissance goldmine for attackers.
- **Fix:** Set `acl = "private"` **and** add an `aws_s3_bucket_public_access_block` with all
  four flags `true` so no future ACL/policy can accidentally re-expose it.
- **Say:** *"Production logs should never be public. I made the bucket private and added a
  public-access block as a guardrail so it can't be accidentally re-opened."*

## 2. Bucket isn't encrypted at rest 🟡
- **Risk:** Data stored unencrypted. Compliance frameworks (and good practice) require
  encryption at rest for sensitive data.
- **Fix:** Add `aws_s3_bucket_server_side_encryption_configuration` using the existing KMS key.
- **Say:** *"I enabled SSE-KMS so the logs are encrypted at rest, using our own KMS key for
  control and auditability."*

## 3. SSH (port 22) open to `0.0.0.0/0` 🔴 Critical
- **Risk:** The entire internet can attempt to SSH in — constant brute-force/credential-stuffing
  exposure. This is one of the most common ways servers get compromised.
- **Fix:** Restrict to a trusted CIDR, or remove SSH ingress entirely and use **SSM Session
  Manager** (no open port, fully audited).
- **Say:** *"Nobody should expose SSH to the world. I'd lock it to our VPN range, or ideally
  drop port 22 and use Session Manager so there's no inbound SSH at all."*

## 4. App port 8080 open to `0.0.0.0/0` 🟡
- **Risk:** The app server is directly reachable from the internet, bypassing any load
  balancer/WAF, and exposing it to direct attack.
- **Fix:** Allow 8080 **only from the load balancer's security group** (`source_security_group_id`),
  and let the public-facing ALB be the only internet-exposed component.
- **Say:** *"App servers shouldn't take traffic straight from the internet. I put them behind a
  load balancer and only allow the app port from the LB's security group."*

## 5. Egress allows everything (`protocol = "-1"`, `0.0.0.0/0`) 🟡
- **Risk:** A compromised instance can exfiltrate data anywhere or call out to an attacker's
  command-and-control server. Unrestricted egress removes a key containment control.
- **Fix:** Restrict egress to what's needed (e.g. HTTPS/443). Note: some orgs allow broad
  egress by policy — if you keep it, *say why*.
- **Say:** *"I scoped egress to the ports/destinations the app actually needs, so a compromised
  host can't freely exfiltrate data."*

## 6. IAM policy grants `Action = "*"` on `Resource = "*"` 🔴 Critical
- **Risk:** This is **full administrator access to the whole account**. If the app (or its
  credentials) is compromised, the attacker owns everything — delete databases, create users,
  spin up crypto miners. Massive blast radius.
- **Fix:** Apply **least privilege** — list only the specific actions on the specific resource
  ARNs the app needs (here, read/write/list on just the logs bucket).
- **Say:** *"`*` on `*` is full admin — the biggest risk here. I scoped the policy to exactly
  the S3 actions on exactly the logs bucket, following least privilege so a compromise can't
  spread."*

---

## Bonus — KMS key hardening 🟢
- **Risk:** No automatic key rotation, and a short 7-day deletion window.
- **Fix:** `enable_key_rotation = true` and a longer `deletion_window_in_days` (e.g. 30).
- **Say:** *"I enabled annual key rotation and widened the deletion window so an accidental
  key deletion is recoverable."*

---

## How an interviewer scores this
| Signal | Weak answer | Strong answer |
|--------|-------------|---------------|
| Spotting issues | Finds the `*` policy only | Finds all 6, prioritizes by severity |
| Reasoning | "It's insecure" | Explains blast radius & attacker's view |
| Fixes | Tweaks one line | Adds guardrails (public-access block, SG-to-SG, least privilege) |
| Judgment | Over-locks everything blindly | Knows when broad egress is acceptable *and says so* |

**Pattern recognition to carry away:** whenever you see `0.0.0.0/0` on a sensitive port, a
`public-*` ACL, or `*` in an IAM action/resource — stop and justify it. Those three patterns
catch the majority of real-world cloud misconfigurations.
