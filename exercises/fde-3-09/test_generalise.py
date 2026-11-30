"""Grader for FDE 3.09. Run against your generalise.py."""
from generalise import RESULT


def test_scope():
    assert RESULT["candidates_total"] == 12
    assert RESULT["absorb"] == 7
    assert RESULT["keep_custom"] == 3
    assert RESULT["retire"] == 2


def test_layers():
    assert RESULT["absorb_by_layer"] == {
        "integration": 3,
        "data": 1,
        "evaluation": 2,
        "adoption": 1,
    }


def test_absorb_names():
    assert RESULT["absorb_names"] == [
        "SFTP drop reconciler with manifest check",
        "Customer policy-document chunker",
        "Eval gate for release candidates",
        "Legacy identifier scrubber for logs",
        "Shadow-mode comparison harness",
        "Kill-switch and rollback drill kit",
        "Walkthrough evidence pack generator",
    ]


def test_retire_names():
    assert RESULT["retire_names"] == [
        "Single-customer rota import (night shift)",
        "One-off spreadsheet macro bridge",
    ]


def test_maintenance():
    assert RESULT["maintenance_total_hours"] == 645
    assert RESULT["absorb_maintenance_hours"] == 275
    assert RESULT["keep_custom_maintenance_hours"] == 70
    assert RESULT["retire_maintenance_hours"] == 300


def test_reach():
    assert RESULT["customers_covered_by_absorb"] == 29


def test_eval():
    assert RESULT["mean_eval_absorb_pct"] == 83.4
