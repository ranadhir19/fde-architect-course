"""Grader for FDE 3.05. Run against your incident.py."""
from incident import RESULT


def test_totals():
    assert RESULT["records_total"] == 12
    assert RESULT["phi_records"] == 6


def test_phi_split():
    assert RESULT["external_phi_records"] == 3
    assert RESULT["internal_phi_records"] == 3
    assert RESULT["external_phi_ids"] == [3, 6, 9]


def test_first_and_window():
    assert RESULT["first_external_phi_minute"] == -38
    assert RESULT["detection_lag_minutes"] == 38
    assert RESULT["exposure_window_minutes"] == 85


def test_severity():
    assert RESULT["severity"] == "SEV1"


def test_containment():
    assert RESULT["time_to_contain_minutes"] == 47
    assert RESULT["containment_within_deadline"] is True


def test_notification():
    assert RESULT["notification_minutes"] == 185
    assert RESULT["notification_within_deadline"] is True


def test_verdict():
    assert RESULT["verdict"] == "contained_and_notified"
