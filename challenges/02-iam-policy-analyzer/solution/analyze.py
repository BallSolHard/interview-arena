#!/usr/bin/env python3
"""Reference solution: IAM policy danger analyzer.

Reads an IAM policy JSON file and reports statements that grant dangerous
permissions (overly broad actions or resources).

Usage:
    python analyze.py ../policy.json

Exits non-zero if any HIGH-severity finding is present, so it can be used as a
CI gate.
"""
from __future__ import annotations

import argparse
import json
import sys
from typing import Any


# ---------------------------------------------------------------------------
# Stage 1 — helpers for messy real-world JSON
# ---------------------------------------------------------------------------
def normalize_to_list(value: Any) -> list[str]:
    """IAM fields like Action/Resource may be a single string OR a list.

    Always return a list of strings so the rest of the code can assume one shape.
    A missing value (None) becomes an empty list.
    """
    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    return list(value)


# ---------------------------------------------------------------------------
# Stage 2 — detect overly broad ACTIONS
# ---------------------------------------------------------------------------
def is_admin_action(actions: list[str]) -> bool:
    """True if the actions include the all-powerful "*" (every action)."""
    return "*" in actions


def service_wildcards(actions: list[str]) -> list[str]:
    """Return actions that wildcard an entire service, e.g. "s3:*" or "iam:*".

    "*" alone is handled by is_admin_action, so it's excluded here.
    """
    return [a for a in actions if a.endswith(":*")]


# ---------------------------------------------------------------------------
# Stage 3 — detect overly broad RESOURCES
# ---------------------------------------------------------------------------
def has_wildcard_resource(resources: list[str]) -> bool:
    """True if the statement applies to every resource ("*")."""
    return "*" in resources


# ---------------------------------------------------------------------------
# Stage 4 — tie it together, handling edge cases
# ---------------------------------------------------------------------------
def analyze_statement(statement: dict) -> list[dict]:
    """Return a list of findings for a single statement.

    Only Allow statements grant privileges, so Deny statements are skipped
    (a broad Deny is not a security risk — it restricts).
    """
    findings: list[dict] = []

    if statement.get("Effect") != "Allow":
        return findings

    sid = statement.get("Sid", "(no Sid)")
    actions = normalize_to_list(statement.get("Action"))
    resources = normalize_to_list(statement.get("Resource"))

    if is_admin_action(actions):
        findings.append({
            "sid": sid,
            "code": "ADMIN_ALL_ACTIONS",
            "severity": "HIGH",
            "message": 'Action "*" grants every possible action (full admin).',
        })

    for sw in service_wildcards(actions):
        findings.append({
            "sid": sid,
            "code": "SERVICE_WILDCARD",
            "severity": "MEDIUM",
            "message": f'Action "{sw}" grants every action in that service.',
        })

    if has_wildcard_resource(resources):
        findings.append({
            "sid": sid,
            "code": "WILDCARD_RESOURCE",
            "severity": "MEDIUM",
            "message": 'Resource "*" applies these permissions to every resource.',
        })

    return findings


def analyze_policy(policy: dict) -> list[dict]:
    """Analyze a whole policy document and return all findings in order."""
    statements = normalize_statements(policy.get("Statement"))
    findings: list[dict] = []
    for statement in statements:
        findings.extend(analyze_statement(statement))
    return findings


def normalize_statements(statement_field: Any) -> list[dict]:
    """Statement may be a single dict or a list of dicts. Always return a list."""
    if statement_field is None:
        return []
    if isinstance(statement_field, dict):
        return [statement_field]
    return list(statement_field)


def load_policy(path: str) -> dict:
    """Load and parse a policy JSON file."""
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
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

    # Non-zero exit if any HIGH finding — useful as a CI gate.
    has_high = any(f["severity"] == "HIGH" for f in findings)
    return 1 if has_high else 0


if __name__ == "__main__":
    sys.exit(main())
