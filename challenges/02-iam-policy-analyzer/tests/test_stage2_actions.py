"""Stage 2 — broad actions. Run: pytest tests/test_stage2_actions.py"""
import analyze


def test_star_is_admin():
    assert analyze.is_admin_action(["*"]) is True


def test_specific_actions_are_not_admin():
    assert analyze.is_admin_action(["s3:GetObject", "ec2:DescribeInstances"]) is False


def test_service_wildcard_detected():
    assert analyze.service_wildcards(["s3:*", "s3:GetObject"]) == ["s3:*"]


def test_multiple_service_wildcards():
    assert analyze.service_wildcards(["s3:*", "iam:*", "ec2:DescribeInstances"]) == [
        "s3:*",
        "iam:*",
    ]


def test_bare_star_is_not_a_service_wildcard():
    # "*" is full admin, handled separately — it must NOT show up here.
    assert analyze.service_wildcards(["*"]) == []
