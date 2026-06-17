# Interview Arena — Cloud, DevOps & Security Practice

A hands-on practice repo for technical interviews in **Cloud / DevOps / Security Engineering**
(Amazon/AWS-style). Clone it, work through the challenges, and **verify your own work**
with the included checks.

There are two halves:

| Half | What it is | Where |
|------|------------|-------|
| **Hands-on challenges** | Broken/insecure code you fix, plus a script you build. Self-verifiable. | [`challenges/`](challenges/) |
| **Question bank** | ~150 AWS/DevOps interview questions with model answers, by topic. | [`question-bank/`](question-bank/) |

---

## How to use this repo

### 1. Clone it
```bash
git clone <your-fork-url> interview-arena
cd interview-arena
```

### 2. Pick a challenge and read its `README.md`
Each challenge folder is self-contained:
- A `README.md` describing the task and how you'll be assessed.
- The starter code (broken, insecure, or incomplete).
- A `SOLUTION.md` with the full answer and reasoning — **don't open it until you've tried**.
- A way to **verify** your work (a test suite, a linter, or a checklist).

### 3. Do the work, then verify
From the repo root:
```bash
./scripts/verify.sh        # runs every check it can find
```
Or verify one challenge at a time — see each challenge's README.

### 4. Review the model answer
Compare your reasoning to `SOLUTION.md`. The *reasoning* matters more than the diff —
in a real interview you have to explain **why** each change is correct.

---

## The challenges

| # | Challenge | Skills tested | Verify with |
|---|-----------|---------------|-------------|
| 1 | [Fix the insecure AWS baseline](challenges/01-terraform-security/) | Terraform, AWS security, least privilege | `terraform validate` + checklist |
| 2 | [Build an IAM policy analyzer](challenges/02-iam-policy-analyzer/) | Python, IAM, JSON, testing | `pytest` (staged tests) |
| 3 | [Harden a GitHub Actions pipeline](challenges/03-github-actions-security/) | CI/CD, DevSecOps, OIDC | `yamllint` + checklist |
| 4 | [Review a Python API PR](challenges/04-code-review-python-api/) | Code review, judgment, communication | Written review vs. answer key |

**Suggested order:** 1 → 2 → 3 → 4. Challenge 2 is progressive — its tests unlock in
stages (`stage 1` … `stage 4`), each building on the last.

---

## The question bank

[`question-bank/`](question-bank/) has 10 sections covering everything from "what is DNS?"
to "design a highly available three-tier app" to Amazon-style behavioural questions.
Use it for rapid-fire drilling — read the question, answer out loud, then check yourself.

1. [Internet, DNS & Browser Fundamentals](question-bank/section-01-internet-dns-browser.md)
2. [AWS Networking Fundamentals](question-bank/section-02-aws-networking.md)
3. [Load Balancing, Scaling & Compute](question-bank/section-03-load-balancing-scaling-compute.md)
4. [IAM & Security](question-bank/section-04-iam-security.md)
5. [Linux, Troubleshooting & Operations](question-bank/section-05-linux-troubleshooting-ops.md)
6. [CI/CD & DevOps](question-bank/section-06-cicd-devops.md)
7. [Databases, Storage & Backups](question-bank/section-07-databases-storage-backups.md)
8. [Monitoring, Logging & Observability](question-bank/section-08-monitoring-logging-observability.md)
9. [Architecture & System Design](question-bank/section-09-architecture-system-design.md)
10. [Behavioural / Leadership-Style](question-bank/section-10-behavioural.md)

---

## Prerequisites

You don't need a real AWS account or to deploy anything — every check runs locally.

| Tool | Needed for | Install |
|------|-----------|---------|
| Python 3.9+ | Challenge 2 | [python.org](https://www.python.org/downloads/) |
| `pytest` | Challenge 2 tests | `pip install -r requirements.txt` |
| Terraform 1.5+ | Challenge 1 (optional) | [terraform install](https://developer.hashicorp.com/terraform/install) |
| `yamllint` | Challenge 3 (optional) | `pip install yamllint` |

The `verify.sh` script skips any check whose tool isn't installed, so you can start with
just Python.

```bash
pip install -r requirements.txt
```

---

## For instructors

See [`INSTRUCTORS.md`](INSTRUCTORS.md) for how to run these as timed exercises, what to
look for in candidates' answers, and a scoring rubric.

> **Honour system:** every challenge ships with its full solution in the repo. If you're
> using this to practice, the discipline is *try first, verify, then read the solution* —
> reading the answer key first only cheats yourself out of the rep.
