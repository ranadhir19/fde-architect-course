"""Starter for FDE 3.04. Copy to rollout.py and complete it.

Compute every value from the delivered file at run time.
The grader imports RESULT from your rollout.py; accuracy
is scored against SOLUTION.md with RUBRIC.md.

The scoring is specified exactly, so packs reproduce:
  - rollout.json holds fourteen days, each with day,
    stage ("shadow" or "canary"), canary_error_pct,
    control_error_pct, override_pct, p95_latency_ms
    and tickets; plus the agreed thresholds.
  - A day's status is the first failing check, in this
    order: "kill" when the canary error rate minus the
    control error rate, rounded to one decimal, is
    greater than the kill threshold (2.0 points);
    "hold" when override_pct is greater than 30 or
    p95_latency_ms is greater than 2500; otherwise
    "clean".
  - first_kill_day is the earliest kill day, or None.
  - max_error_delta is the largest rounded daily delta.
  - mean_override_canary is the mean override_pct over
    canary-stage days only, rounded to one decimal.
  - Verdict: "rollback" when at least one kill day;
    "hold_at_canary" when no kill but at least one hold;
    otherwise "promote".
  - Day lists are sorted ascending.
"""
import json
from pathlib import Path

HERE = Path(__file__).parent


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def build_result(days):
    # Replace each placeholder with a computed value.
    return {
        "days_total": 0,
        "shadow_days": 0,
        "canary_days": 0,
        "clean_count": 0,
        "hold_count": 0,
        "kill_count": 0,
        "clean_ids": [],
        "hold_ids": [],
        "kill_ids": [],
        "first_kill_day": None,
        "max_error_delta": 0.0,
        "mean_override_canary": 0.0,
        "verdict": "",              # per the verdict rules
    }


RESULT = build_result(load("rollout.json")["days"])

if __name__ == "__main__":
    for key, value in RESULT.items():
        print(f"{key}: {value}")
