# Challenge 4 — Review Answer Key

Read after your own review. Count how many you caught.

| # | Type | Finding | Why it's bad | Fix |
|---|------|---------|--------------|-----|
| 1 | 🔴 Security | **SQL injection** in `get_user` — query is built by string concatenation | A `username` like `' OR '1'='1` dumps/bypasses everything | Use a parameterized query: `cur.execute("... WHERE username = ?", (username,))` |
| 2 | 🔴 Security | **Hard-coded secret** `DB_PASSWORD = "SuperSecret123!"` | Secrets in code leak via git history | Load from env var / Secrets Manager; rotate the leaked one |
| 3 | 🔴 Security | **Broken auth** — `password == "admin"` checks a literal, not the user's real password | Anyone who sends `password=admin` logs in as any user | Verify against a stored **hashed** password (e.g. bcrypt) |
| 4 | 🔴 Security | `debug=True` in production | Exposes the interactive debugger / RCE and stack traces | Disable debug in prod; drive via config/env |
| 5 | 🟠 Correctness | `request.form["username"]` raises **KeyError** if the field is missing | A request without the field 500s | Use `.get()` and validate inputs; return 400 on missing |
| 6 | 🟠 Correctness | DB connection in `get_user` is **never closed** | Leaks connections under load | Use a context manager / `try/finally`, or connection pooling |
| 7 | 🟡 Quality | `user[2]` magic index for role | Unclear, breaks if columns change | Use named access (`sqlite3.Row`) or a dataclass |
| 8 | 🟡 Quality | Same generic `{"status": "fail"}` + no logging | Hard to debug; also fine for not leaking which field failed | Add structured logging (without logging secrets) |

**Bonus / discussion:** no rate limiting (brute force), no HTTPS enforcement, `host="0.0.0.0"`
binds all interfaces — fine behind a load balancer, risky if exposed directly.

**How it's scored:** catching SQL injection + the fake password check + the hard-coded secret
is table stakes. Strong reviewers also explain the *impact* and write *kind, actionable*
comments — that's the real signal.
