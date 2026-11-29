"""Grader for FDE 3.08. Run against your audit.py."""
from audit import RESULT


def test_scope():
    assert RESULT["areas_audited"] == 14
    assert RESULT["broken"] == 6
    assert RESULT["unloved"] == 3
    assert RESULT["sound"] == 5


def test_critical_and_layers():
    assert RESULT["critical_broken"] == 3
    assert RESULT["broken_by_layer"] == {
        "data": 2,
        "prompt": 1,
        "evaluation": 2,
        "integration": 1,
    }
    assert RESULT["core_broken"] == 0


def test_complaints():
    assert RESULT["complaints_total"] == 48
    assert RESULT["complaints_reproduced"] == 19
    assert RESULT["complaints_not_reproduced"] == 22
    assert RESULT["complaints_duplicate"] == 7
    assert RESULT["reproduced_pct"] == 39.6


def test_core_eval():
    assert RESULT["fresh_eval_questions"] == 200
    assert RESULT["fresh_eval_correct"] == 164
    assert RESULT["core_accuracy_pct"] == 82.0
    assert RESULT["core_pass"] is True


def test_costs():
    assert RESULT["repair_cost_usd"] == 38000
    assert RESULT["rebuild_cost_usd"] == 140000
    assert RESULT["repair_cost_pct_of_rebuild"] == 27.1


def test_duration():
    assert RESULT["repair_weeks"] == 5
    assert RESULT["rebuild_weeks"] == 16


def test_verdict():
    assert RESULT["verdict"] == "repair"
