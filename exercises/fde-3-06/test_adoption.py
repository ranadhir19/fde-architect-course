"""Grader for FDE 3.06. Run against your adoption.py."""
from adoption import RESULT


def test_totals():
    assert RESULT["eligible_total"] == 100
    assert RESULT["week1_active_total"] == 66
    assert RESULT["week6_active_total"] == 51


def test_activation_and_sustained():
    assert RESULT["activation_pct"] == 66.0
    assert RESULT["sustained_pct"] == 51.0
    assert RESULT["activation_meets_target"] is True
    assert RESULT["sustained_meets_target"] is True


def test_tasks():
    assert RESULT["system_tasks_total"] == 660
    assert RESULT["total_tasks_total"] == 1200
    assert RESULT["system_share_pct"] == 55.0
    assert RESULT["workaround_pct"] == 45.0
    assert RESULT["workaround_meets_target"] is False


def test_champions():
    assert RESULT["champions_trained_total"] == 5
    assert RESULT["champions_needed_total"] == 8
    assert RESULT["champion_coverage_pct"] == 62.5
    assert RESULT["champion_meets_target"] is False


def test_cohorts():
    assert RESULT["cohort_sustained_pct"] == {
        "Dispatch": 75.0,
        "Billing": 36.0,
        "Field Operations": 34.3,
    }
    assert RESULT["cohorts_meeting_sustained"] == 1


def test_target_flags():
    assert RESULT["activation_meets_target"] is True
    assert RESULT["sustained_meets_target"] is True
    assert RESULT["workaround_meets_target"] is False
    assert RESULT["champion_meets_target"] is False


def test_verdict():
    assert RESULT["verdict"] == "adopted_with_risk"
