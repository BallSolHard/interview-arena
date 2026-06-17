"""Stage 3 — broad resources. Run: pytest tests/test_stage3_resources.py"""
import analyze


def test_wildcard_resource_detected():
    assert analyze.has_wildcard_resource(["*"]) is True


def test_specific_arn_is_not_wildcard():
    assert analyze.has_wildcard_resource(
        ["arn:aws:s3:::company-prod-logs/*"]
    ) is False


def test_wildcard_among_specific_resources_is_detected():
    assert analyze.has_wildcard_resource(
        ["arn:aws:s3:::my-bucket", "*"]
    ) is True


def test_empty_resources_is_false():
    assert analyze.has_wildcard_resource([]) is False
