"""Stage 4 — end-to-end on the real policy.json. Run: pytest tests/test_stage4_policy.py"""
import os

import analyze

POLICY_PATH = os.path.join(os.path.dirname(__file__), "..", "policy.json")


def codes(findings):
    return {(f["sid"], f["code"]) for f in findings}


def test_allow_admin_statement_flags_admin_and_resource():
    stmt = {"Sid": "AdminAccess", "Effect": "Allow", "Action": "*", "Resource": "*"}
    result = analyze.analyze_statement(stmt)
    found = {f["code"] for f in result}
    assert "ADMIN_ALL_ACTIONS" in found
    assert "WILDCARD_RESOURCE" in found


def test_deny_statement_is_never_flagged():
    # A broad Deny restricts access — it is not a privilege risk.
    stmt = {"Sid": "DenyAll", "Effect": "Deny", "Action": "*", "Resource": "*"}
    assert analyze.analyze_statement(stmt) == []


def test_admin_action_is_high_severity():
    stmt = {"Sid": "X", "Effect": "Allow", "Action": "*", "Resource": "arn:aws:s3:::b"}
    result = analyze.analyze_statement(stmt)
    admin = [f for f in result if f["code"] == "ADMIN_ALL_ACTIONS"][0]
    assert admin["severity"] == "HIGH"


def test_full_policy_findings():
    policy = analyze.load_policy(POLICY_PATH)
    findings = analyze.analyze_policy(policy)
    got = codes(findings)

    # AdminAccess (Allow): admin action + wildcard resource
    assert ("AdminAccess", "ADMIN_ALL_ACTIONS") in got
    assert ("AdminAccess", "WILDCARD_RESOURCE") in got
    # S3Access (Allow): s3:* service wildcard + wildcard resource
    assert ("S3Access", "SERVICE_WILDCARD") in got
    assert ("S3Access", "WILDCARD_RESOURCE") in got
    # DenyDeleteBucket (Deny): nothing
    assert not any(sid == "DenyDeleteBucket" for sid, _ in got)

    # Exactly 4 findings total for this policy.
    assert len(findings) == 4
