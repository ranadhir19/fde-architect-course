"""Starter for FDE 3.07. Copy to value.py and complete it.

Compute every value from the delivered file at run time.
The grader imports RESULT from your value.py; accuracy
is scored against SOLUTION.md with RUBRIC.md.

The scoring is specified exactly, so packs reproduce:
  - value.json holds a baseline (context only), canary and
    control groups (items, minutes per item, error pct),
    three segments (canary items, canary and control minutes
    per item, canary and control error pct), the agreed
    loaded cost per hour, the rework cost per error, the
    sample floor, and the period costs.
  - The comparator of record is the concurrent control
    group; the baseline never enters a RESULT value.
  - minutes_saved_per_item is control minus canary minutes;
    total minutes saved applies it to the canary items.
  - time_value_usd is hours saved at the loaded cost.
  - errors_avoided applies the error-rate delta (control
    minus canary, in percentage points) to the canary items;
    rework_value_usd prices it at the rework cost.
  - gross_benefit_usd is time value plus rework value;
    total_cost_usd is platform plus run plus build
    amortised; net is gross minus total cost; roi_pct is
    net over total cost; benefit_cost_ratio is gross over
    total cost.
  - Each segment's gross is its own time value plus its own
    rework value on its own counts; negative_segments lists
    the segments whose gross is below zero, in file order.
  - sample_ok is True when both groups meet the floor.
  - Verdict: "proven" when sample_ok, net positive and no
    negative segment; "proven_with_carveout" when sample_ok,
    net positive and at least one negative segment;
    otherwise "not_proven".
  - Percentages rounded to one decimal place, the ratio to
    two, money to whole dollars.
"""
import json
from pathlib import Path

HERE = Path(__file__).parent


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def build_result(data):
    # Replace each placeholder with a computed value.
    return {
        "canary_items": 0,
        "control_items": 0,
        "sample_ok": False,
        "minutes_saved_per_item": 0.0,
        "total_minutes_saved": 0.0,
        "hours_saved": 0.0,
        "time_value_usd": 0,
        "errors_avoided": 0,
        "rework_value_usd": 0,
        "gross_benefit_usd": 0,
        "total_cost_usd": 0,
        "net_benefit_usd": 0,
        "roi_pct": 0.0,
        "benefit_cost_ratio": 0.0,
        "segment_gross_usd": {},
        "negative_segments": [],
        "segments_negative": 0,
        "verdict": "",                # per the verdict rules
    }


RESULT = build_result(load("value.json"))

if __name__ == "__main__":
    for key, value in RESULT.items():
        print(f"{key}: {value}")
