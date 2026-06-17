#!/usr/bin/env python3
"""IAM policy danger analyzer — YOUR WORKING FILE.

Goal: read an IAM policy JSON file and report statements that grant dangerous
(overly broad) permissions.

You'll build this in 4 small stages. Implement one function, run its test, see it
go green, then move to the next. Each stage builds on the last.

    pytest tests/test_stage1_helpers.py     # then stage2, stage3, stage4
    pytest                                  # run everything

Replace each `raise NotImplementedError(...)` with your code. The docstrings tell
you exactly what each function must do. The reference solution is in
solution/analyze.py — try first!
"""
from __future__ import annotations

import argparse
import json
import sys
from typing import Any


# ===========================================================================
# STAGE 1 — Handle messy JSON shapes
# ===========================================================================
def normalize_to_list(value: Any) -> list[str]:
    """IAM fields like Action/Resource can be a single string OR a list of strings.

    Return a list every time so the rest of the code only deals with one shape:
        "*"              -> ["*"]
        ["s3:Get", ...]  -> ["s3:Get", ...]
        None             -> []

    HINT: check `isinstance(value, str)`; handle None first.
    """
    raise NotImplementedError("Stage 1: implement normalize_to_list")


# ===========================================================================
# STAGE 2 — Detect overly broad ACTIONS
# ===========================================================================
def is_admin_action(actions: list[str]) -> bool:
    """Return True if `actions` contains "*" (which means EVERY action = admin).

    HINT: one line — is "*" in the list?
    """
    raise NotImplementedError("Stage 2: implement is_admin_action")


def service_wildcards(actions: list[str]) -> list[str]:
    """Return the actions that wildcard a whole service, e.g. "s3:*", "iam:*".

    These end with ":*". Do NOT include a bare "*" (that's is_admin_action's job).

    HINT: a list comprehension filtering on `a.endswith(":*")`.
    """
    raise NotImplementedError("Stage 2: implement service_wildcards")


# ===========================================================================
# STAGE 3 — Detect overly broad RESOURCES
# ===========================================================================
def has_wildcard_resource(resources: list[str]) -> bool:
    """Return True if `resources` contains "*" (applies to EVERY resource)."""
    raise NotImplementedError("Stage 3: implement has_wildcard_resource")


# ===========================================================================
# STAGE 4 — Put it together, and handle the tricky cases
# ===========================================================================
def analyze_statement(statement: dict) -> list[dict]:
    """Return a list of findings for ONE statement.

    A finding is a dict shaped like:
        {"sid": <Sid or "(no Sid)">, "code": <CODE>, "severity": <"HIGH"/"MEDIUM">,
         "message": <human-readable explanation>}

    Rules to emit (only for statements where Effect == "Allow"!):
      - is_admin_action(actions) is True ->
            code="ADMIN_ALL_ACTIONS", severity="HIGH"
      - each action from service_wildcards(actions) ->
            code="SERVICE_WILDCARD", severity="MEDIUM"
      - has_wildcard_resource(resources) is True ->
            code="WILDCARD_RESOURCE", severity="MEDIUM"

    IMPORTANT edge case: a Deny statement does NOT grant privileges, so it is never
    dangerous here — return an empty list for it.

    HINT: use normalize_to_list on statement.get("Action") and ("Resource").
          Use statement.get("Sid", "(no Sid)") for the Sid.
    """
    raise NotImplementedError("Stage 4: implement analyze_statement")


def analyze_policy(policy: dict) -> list[dict]:
    """Analyze a whole policy and return all findings, in statement order.

    HINT: use normalize_statements(policy.get("Statement")), then loop and
          extend a results list with analyze_statement(each).
    """
    raise NotImplementedError("Stage 4: implement analyze_policy")


# ---------------------------------------------------------------------------
# Provided for you — no need to change below this line.
# ---------------------------------------------------------------------------
def normalize_statements(statement_field: Any) -> list[dict]:
    """Statement may be a single dict or a list of dicts. Always return a list."""
    if statement_field is None:
        return []
    if isinstance(statement_field, dict):
        return [statement_field]
    return list(statement_field)


def load_policy(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def format_findings(findings: list[dict]) -> str:
    if not findings:
        return "✅ No dangerous statements found."
    lines = [f"Found {len(findings)} issue(s):", ""]
    for f in findings:
        lines.append(f"  [{f['severity']:<6}] {f['sid']}: {f['message']}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Find dangerous IAM policy statements.")
    parser.add_argument("policy_file", help="Path to an IAM policy JSON file")
    args = parser.parse_args(argv)

    policy = load_policy(args.policy_file)
    findings = analyze_policy(policy)
    print(format_findings(findings))

    has_high = any(f["severity"] == "HIGH" for f in findings)
    return 1 if has_high else 0


if __name__ == "__main__":
    sys.exit(main())
