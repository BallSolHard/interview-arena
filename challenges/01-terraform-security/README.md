# Challenge 1 — Fix the Insecure AWS Baseline

**Skills:** Terraform, AWS security, least privilege
**Time:** 30–45 min · **Difficulty:** ⭐ Beginner-friendly (pick your level below)

A teammate wrote some Terraform to set up an S3 bucket, a firewall (security group),
an IAM permission policy, and an encryption key. It works — but it's full of security
holes that would never pass a real review.

**Your job:** find the security problems, fix the code, and be able to **explain why**
each change matters. The "why" is what an interviewer actually grades.

The broken code is in [`insecure-main.tf`](insecure-main.tf).

---

## 🧭 New to this? Read this first (2 min)

**What is Terraform?** It's a tool where you *describe* the cloud infrastructure you want
in text files (`.tf`), and it creates it for you. Each `resource "type" "name" { ... }`
block describes one thing — a bucket, a firewall rule, etc. You don't need to deploy
anything for this challenge; you only edit text.

**The 4 things in this file:**
| Block | Plain English |
|-------|---------------|
| `aws_s3_bucket` + `aws_s3_bucket_acl` | A storage bucket for log files, and who can read it. |
| `aws_security_group` | A firewall: which network traffic is allowed in (`ingress`) and out (`egress`). |
| `aws_iam_policy` | A permission slip: what AWS actions the app is allowed to perform. |
| `aws_kms_key` | An encryption key. |

**Two rules that catch ~80% of these issues:**
1. **`0.0.0.0/0` means "the entire internet."** Letting the whole internet into sensitive
   ports (like SSH/22) is dangerous.
2. **`*` means "everything / no limits."** `Action = "*"` and `Resource = "*"` together
   means "this app can do anything to everything" — the opposite of *least privilege*.

New terms (SSH, IAM, least privilege, KMS…) are explained in the repo's
[GLOSSARY.md](../../GLOSSARY.md).

---

## Pick your level

You'll do the same task either way — just with more or less help.

### 🟢 Level 1 — Guided (no experience needed)
Open [`HINTS.md`](HINTS.md). It walks you, block by block, with leading questions like
*"Who can read this log bucket right now? Should the public be able to?"* Fix one block,
read the next hint, repeat. Then verify (below) and read the solution.

### 🟡 Level 2 — Standard
Find the issues yourself using the two rules above. There are **6 distinct problems**
across the four resources. Write down each problem + your fix + one sentence of reasoning.

### 🔴 Level 3 — Interview mode
Set a 20-minute timer. Identify every risk, fix the code, and **explain each change out
loud** as if to an interviewer. No hints, no solution until time's up.

---

## How to do the challenge

1. **Copy** the broken file to a working file you'll edit:
   ```bash
   cp insecure-main.tf main.tf
   ```
2. Edit `main.tf` to fix the problems. Leave `insecure-main.tf` untouched (it's the reference).
3. **Verify** your work:
   ```bash
   ../../scripts/verify.sh 01
   ```
   This runs `terraform fmt -check` and `terraform validate` **if Terraform is installed**,
   and always runs a keyword checklist that flags obvious leftover problems (like
   `public-read` or `Action = "*"`). It is a helper, not a grader — passing the checklist
   means you removed the obvious red flags, not that your reasoning is complete.

   > No Terraform installed? That's fine — the checklist still runs. Installing Terraform
   > is optional and only adds syntax validation.

4. Compare your reasoning with [`SOLUTION.md`](SOLUTION.md) — including the corrected file
   in [`solution/main.tf`](solution/main.tf).

---

## What "done" looks like

- [ ] The log bucket is **not** public, and blocks public access.
- [ ] SSH (port 22) is **not** open to `0.0.0.0/0`.
- [ ] The app port is only as open as it needs to be.
- [ ] Egress isn't a blanket "allow everything" (or you can justify why).
- [ ] The IAM policy follows **least privilege** — no `Action = "*"` on `Resource = "*"`.
- [ ] You can explain, in one sentence each, *why* every change reduces risk.

> 💡 The point isn't to memorize the fixes — it's to recognize the *patterns*
> (`0.0.0.0/0`, `*`, "public", no encryption) so you catch them anywhere.
