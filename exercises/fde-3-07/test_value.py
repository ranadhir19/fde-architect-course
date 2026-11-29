"""Grader for FDE 3.07. Run against your value.py."""
from value import RESULT


def test_sample():
    assert RESULT["canary_items"] == 12000
    assert RESULT["control_items"] == 12000
    assert RESULT["sample_ok"] is True


def test_time():
    assert RESULT["minutes_saved_per_item"] == 3.5
    assert RESULT["total_minutes_saved"] == 42000.0
    assert RESULT["hours_saved"] == 700.0
    assert RESULT["time_value_usd"] == 33600


def test_errors():
    assert RESULT["errors_avoided"] == 192
    assert RESULT["rework_value_usd"] == 4992


def test_gross():
    assert RESULT["gross_benefit_usd"] == 38592


def test_costs_and_net():
    assert RESULT["total_cost_usd"] == 24000
    assert RESULT["net_benefit_usd"] == 14592
    assert RESULT["roi_pct"] == 60.8
    assert RESULT["benefit_cost_ratio"] == 1.61


def test_segments():
    assert RESULT["segment_gross_usd"] == {
        "Standard invoices": 33714,
        "Cross-border": 6920,
        "Hazmat exceptions": -2042,
    }
    assert RESULT["negative_segments"] == ["Hazmat exceptions"]
    assert RESULT["segments_negative"] == 1


def test_verdict():
    assert RESULT["verdict"] == "proven_with_carveout"
