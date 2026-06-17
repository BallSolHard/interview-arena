# Challenge 2 — Build an IAM Policy Analyzer (Python)

**Skills:** Python, IAM, JSON · **Time:** 30–60 min · **Difficulty:** ⭐ Beginner-friendly, staged

Write a Python script that reads an IAM policy JSON file ([`policy.json`](policy.json)) and
flags **dangerous statements** — ones that grant too much power.

You build it in **4 small stages**. Each stage = one function + a test that proves it works.
Implement, run the test, watch it go green, move on. You always know if you're right.

---

## 🧭 New to Python? The plan in plain English
A "dangerous" IAM statement is usually one of:
- **`Action: "*"`** — can do *everything* (full admin). 🔴
- **`s3:*`** — can do everything in a whole service. 🟡
- **`Resource: "*"`** — applies to *every* resource. 🟡

You'll write small functions that detect each of these. The file
[`analyze.py`](analyze.py) already has the function names, docstrings, and hints —
you just fill in the bodies where it says `raise NotImplementedError`.

---

## Step by step

```bash
# 1. From the repo root, install the one dependency:
pip install -r requirements.txt        # (or: pip install pytest)

# 2. Go to this challenge:
cd challenges/02-iam-policy-analyzer

# 3. Open analyze.py and do the stages in order, testing each:
pytest tests/test_stage1_helpers.py     # Stage 1: normalize_to_list
pytest tests/test_stage2_actions.py     # Stage 2: broad actions
pytest tests/test_stage3_resources.py   # Stage 3: broad resources
pytest tests/test_stage4_policy.py      # Stage 4: tie it together

# 4. When all stages pass, run the whole suite:
pytest                                  # should say "17 passed"

# 5. Run your finished tool against the real policy:
python analyze.py policy.json
```

Expected final output:
```
Found 4 issue(s):

  [HIGH  ] AdminAccess: Action "*" grants every possible action (full admin).
  [MEDIUM] AdminAccess: Resource "*" applies these permissions to every resource.
  [MEDIUM] S3Access: Action "s3:*" grants every action in that service.
  [MEDIUM] S3Access: Resource "*" applies these permissions to every resource.
```

> 💡 Notice the **Deny** statement is correctly ignored — a broad *Deny* restricts access,
> so it's not a risk. That's the kind of nuance interviewers love.

---

## Verify from the repo root
```bash
./scripts/verify.sh 02
```

## Stuck?
Each function's docstring has a `HINT:`. Still stuck after a real attempt? The full working
version is in [`solution/analyze.py`](solution/analyze.py) — compare, don't copy.

## Stretch goals (optional, for stronger candidates)
- Flag `iam:PassRole` with `Resource: "*"` (a real privilege-escalation path).
- Detect `NotAction` with `Effect: Allow` (a sneaky way to grant broad access).
- Add a `--json` flag that prints findings as JSON for a CI pipeline.
