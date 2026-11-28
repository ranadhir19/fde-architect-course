"""Grader for FDE 3.04. Run against your rollout.py."""
from rollout import RESULT


def test_totals():
    assert RESULT["days_total"] == 14
    assert RESULT["shadow_days"] == 4
    assert RESULT["canary_days"] == 10


def test_status_counts():
    assert RESULT["clean_count"] == 10
    assert RESULT["hold_count"] == 2
    assert RESULT["kill_count"] == 2


def test_status_ids():
    assert RESULT["clean_ids"] == [1, 2, 3, 4, 5, 6, 8, 10, 13, 14]
    assert RESULT["hold_ids"] == [7, 12]
    assert RESULT["kill_ids"] == [9, 11]


def test_first_kill():
    assert RESULT["first_kill_day"] == 9


def test_max_delta():
    assert RESULT["max_error_delta"] == 3.1


def test_mean_override():
    assert RESULT["mean_override_canary"] == 25.4


def test_verdict():
    assert RESULT["verdict"] == "rollback"
