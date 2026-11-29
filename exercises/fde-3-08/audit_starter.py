"""Starter for FDE 3.08. Copy to audit.py and complete it.

Compute every value from the delivered file at run time.
The grader imports RESULT from your audit.py; accuracy
is scored against SOLUTION.md with RUBRIC.md.

The scoring is specified exactly, so packs reproduce:
  - audit.json holds the audited areas (name, layer,
    disposition, severity), the complaint triage counts,
    the fresh eval (questions, correct), the agreed
    thresholds, and the costed options.
  - areas_audited counts every area; broken, unloved and
    sound count the areas by disposition.
  - critical_broken counts broken areas at critical
    severity; broken_by_layer counts broken areas per
    layer, in the order layers first appear among the
    broken areas in the file; core_broken counts broken
    areas in the core layer.
  - complaints_total comes from the triage record;
    reproduced_pct is the reproduced share of the total.
  - core_accuracy_pct is correct over questions on the
    fresh eval; core_pass is True when it meets the agreed
    minimum.
  - repair_cost_pct_of_rebuild is the repair cost as a
    share of the rebuild cost.
  - Verdict, per the agreed decision rules: "retire"
    when core accuracy is below half the agreed minimum;
    "rebuild" when core_pass is False, or any critical
    broken area sits in the core layer, or the repair
    cost share exceeds the agreed maximum; otherwise
    "repair".
  - Percentages rounded to one decimal place, money to
    whole dollars.
"""
import json
from pathlib import Path

HERE = Path(__file__).parent


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def build_result(data):
    # Replace each placeholder with a computed value.
    return {
        "areas_audited": 0,
        "broken": 0,
        "unloved": 0,
        "sound": 0,
        "critical_broken": 0,
        "broken_by_layer": {},
        "core_broken": 0,
        "complaints_total": 0,
        "complaints_reproduced": 0,
        "complaints_not_reproduced": 0,
        "complaints_duplicate": 0,
        "reproduced_pct": 0.0,
        "fresh_eval_questions": 0,
        "fresh_eval_correct": 0,
        "core_accuracy_pct": 0.0,
        "core_pass": False,
        "repair_cost_usd": 0,
        "rebuild_cost_usd": 0,
        "repair_cost_pct_of_rebuild": 0.0,
        "repair_weeks": 0,
        "rebuild_weeks": 0,
        "verdict": "",                # per the decision rules
    }


RESULT = build_result(load("audit.json"))

if __name__ == "__main__":
    for key, value in RESULT.items():
        print(f"{key}: {value}")
