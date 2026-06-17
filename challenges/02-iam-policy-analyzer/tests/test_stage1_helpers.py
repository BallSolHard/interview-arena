"""Stage 1 — normalize_to_list. Run: pytest tests/test_stage1_helpers.py"""
import analyze


def test_single_string_becomes_one_element_list():
    assert analyze.normalize_to_list("*") == ["*"]


def test_list_is_returned_as_a_list():
    assert analyze.normalize_to_list(["s3:GetObject", "s3:PutObject"]) == [
        "s3:GetObject",
        "s3:PutObject",
    ]


def test_none_becomes_empty_list():
    assert analyze.normalize_to_list(None) == []


def test_result_is_always_a_list():
    assert isinstance(analyze.normalize_to_list("iam:PassRole"), list)
