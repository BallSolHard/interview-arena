# Challenge 4 — Review a Python API Pull Request

**Skills:** Code review, security judgment, communication · **Time:** 20–30 min · **Difficulty:** ⭐⭐

A teammate opened a PR with [`app.py`](app.py) — a small login API. It *works*, but you
wouldn't approve it. Review it like you would on a real team.

## 🧭 What "reviewing" means
Read the code top to bottom and for each problem write **3 things**:
1. **Where** (line/function), 2. **Why it's a problem**, 3. **What you'd change**.
Keep it constructive — you're helping a teammate, not scoring points.

## Step by step
1. Open [`app.py`](app.py) and read it slowly.
2. Write your review in a new file `MY_REVIEW.md` (or on paper). Aim for **at least 5 findings**.
3. Categorize each as 🔴 Security / 🟠 Correctness / 🟡 Quality.
4. Compare with the answer key in [`SOLUTION.md`](SOLUTION.md).

## Hints (only if stuck)
- How is the SQL query built? What could a malicious `username` do?
- Is there a secret hard-coded anywhere?
- How is the password actually checked — does it look right?
- Should `debug=True` and `host="0.0.0.0"` ship to production?

There's no automated check here — code review is a human skill. Score yourself against the
answer key: how many did you catch, and were your explanations clear?
