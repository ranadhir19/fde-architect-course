"""Starter for FDE 3.06. Copy to adoption.py and complete it.

Compute every value from the delivered file at run time.
The grader imports RESULT from your adoption.py; accuracy
is scored against SOLUTION.md with RUBRIC.md.

The scoring is specified exactly, so packs reproduce:
  - adoption.json holds three cohorts, each with name,
    eligible, week1_active, week6_active, system_tasks,
    total_tasks, champions_trained and champions_needed;
    plus the agreed thresholds.
  - activation_pct is week-1 active over eligible, across
    all cohorts; sustained_pct is the same for week 6.
  - system_share_pct is system tasks over total tasks in
    week 6; workaround_pct is 100 minus system share,
    computed from the counts.
  - champion_coverage_pct is champions trained over
    champions needed, across all cohorts.
  - cohort_sustained_pct maps each cohort name to its own
    week-6 rate; cohorts_meeting_sustained counts cohorts
    at or above the sustained target.
  - Each target flag is True when its target is met
    (workaround is met at or below its maximum).
  - Verdict: "adopted" when sustained, workaround and
    champion targets all pass; "adopted_with_risk" when
    sustained passes but at least one other misses;
    otherwise "not_adopted".
  - Percentages are rounded to one decimal place.
"""
import json
from pathlib import Path

HERE = Path(__file__).parent


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def build_result(data):
    # Replace each placeholder with a computed value.
    return {
        "eligible_total": 0,
        "week1_active_total": 0,
        "week6_active_total": 0,
        "activation_pct": 0.0,
        "sustained_pct": 0.0,
        "system_tasks_total": 0,
        "total_tasks_total": 0,
        "system_share_pct": 0.0,
        "workaround_pct": 0.0,
        "champions_trained_total": 0,
        "champions_needed_total": 0,
        "champion_coverage_pct": 0.0,
        "cohort_sustained_pct": {},
        "cohorts_meeting_sustained": 0,
        "activation_meets_target": False,
        "sustained_meets_target": False,
        "workaround_meets_target": False,
        "champion_meets_target": False,
        "verdict": "",                # per the verdict rules
    }


RESULT = build_result(load("adoption.json"))

if __name__ == "__main__":
    for key, value in RESULT.items():
        print(f"{key}: {value}")
