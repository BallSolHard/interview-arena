# Challenge 1 — Guided Hints (Level 1)

Work through these in order. After each one, make the fix in your `main.tf`, then move on.
Don't peek at `SOLUTION.md` until you've tried all six. Every hint ends with a question —
answer it for yourself before fixing.

> Reminder of the two rules:
> `0.0.0.0/0` = "the whole internet." `*` = "everything, no limit."

---

### Hint 1 — The log bucket's permissions
Look at the `aws_s3_bucket_acl "logs_acl"` block.
```
acl = "public-read"
```
This means **anyone on the internet can read the files in this bucket.** These are
*production logs* — they often contain IPs, usernames, internal URLs, even tokens.

❓ *Should the public be able to read your production logs?*
→ Change the ACL so it's **private**, and add an `aws_s3_bucket_public_access_block` resource
to slam the door shut (it overrides accidental public settings). See the solution if unsure
what that block looks like.

### Hint 2 — Is the bucket encrypted?
There's no encryption configured on the bucket. Production data should be **encrypted at rest**.

❓ *If someone got the raw storage, could they read the logs in plaintext?*
→ Add server-side encryption (`aws_s3_bucket_server_side_encryption_configuration`),
ideally using the KMS key that's already defined at the bottom of the file.

### Hint 3 — SSH open to the world
In `aws_security_group "app_sg"`, the first `ingress` block opens **port 22 (SSH)** to
`cidr_blocks = ["0.0.0.0/0"]`.

❓ *SSH is remote login to the server. Who actually needs to log in — the whole internet, or
just your office/VPN?*
→ Restrict it to a specific trusted IP range (e.g. your corporate CIDR), or better, remove
public SSH entirely and use **AWS Systems Manager Session Manager** instead. At minimum, no
`0.0.0.0/0` on port 22.

### Hint 4 — The app port
The second `ingress` opens port **8080** to the whole internet.

❓ *Should users hit the app server directly, or should traffic come through a load balancer?*
→ Best practice: only allow 8080 **from the load balancer's security group**, not from the
whole internet. (If this genuinely must be public, at least document why — but in an
interview, "front it with an ALB" is the stronger answer.)

### Hint 5 — Wide-open egress
The `egress` block allows **all protocols to all destinations** (`protocol = "-1"`,
`0.0.0.0/0`).

❓ *Does the app need to talk to the entire internet, or just a few known services?*
→ Tighten egress to what's actually needed (e.g. HTTPS/443 outbound). Unrestricted egress is
how compromised servers exfiltrate data or phone home to attackers. (Some teams allow broad
egress deliberately — if you keep it, be ready to justify it.)

### Hint 6 — The "do anything" IAM policy
The `aws_iam_policy "app_policy"` grants:
```
Action   = "*"
Resource = "*"
```
This is **full admin over the entire account.** It's the single biggest red flag here.

❓ *What does this app actually need to do? Probably read/write one bucket — not delete other
people's databases.*
→ Replace with the **specific actions** on the **specific resources** the app needs. Example:
`s3:GetObject` / `s3:PutObject` scoped to the logs bucket's ARN. This is the
**principle of least privilege**.

---

### Bonus — the KMS key (subtle)
`aws_kms_key "main"` has `deletion_window_in_days = 7` and no automatic key rotation.

❓ *If this key encrypts important data, do you want a short 7-day window before it's gone
forever, and a key that never rotates?*
→ Consider enabling `enable_key_rotation = true` and a longer deletion window (e.g. 30 days).
This one is a "nice to have" — mention it to show depth.

---

Done all six? Run `../../scripts/verify.sh 01`, then open `SOLUTION.md`.
