"""Starter for FDE 3.09. Copy to generalise.py and complete it.

Compute every value from the delivered file at run time.
The grader imports RESULT from your generalise.py;
accuracy is scored against SOLUTION.md with RUBRIC.md.

The scoring is specified exactly, so packs reproduce:
  - generalise.json holds the candidates (name, layer,
    customers_using, customer_specific, eval_pass_pct,
    maintenance_hours_annual) and the agreed thresholds.
  - absorb when customers_using meets the agreed minimum,
    customer_specific is False, and eval_pass_pct meets
    the agreed minimum; retire when customers_using is at
    most the agreed maximum and maintenance meets the
    agreed heavy line; otherwise keep_custom.
  - absorb_by_layer counts absorbed candidates per layer,
    in the order layers first appear among the absorbed
    candidates in the file.
  - absorb_names and retire_names list the candidates in
    file order.
  - maintenance totals sum the annual hours per class;
    customers_covered_by_absorb sums customers_using over
    the absorbed candidates; mean_eval_absorb_pct is the
    mean eval pass rate of the absorbed candidates.
  - Percentages rounded to one decimal place, hours to
    whole hours.
"""
import json
from pathlib import Path

HERE = Path(__file__).parent


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def build_result(data):
    # Replace each placeholder with a computed value.
    return {
        "candidates_total": 0,
        "absorb": 0,
        "keep_custom": 0,
        "retire": 0,
        "absorb_by_layer": {},
        "absorb_names": [],
        "retire_names": [],
        "maintenance_total_hours": 0,
        "absorb_maintenance_hours": 0,
        "keep_custom_maintenance_hours": 0,
        "retire_maintenance_hours": 0,
        "customers_covered_by_absorb": 0,
        "mean_eval_absorb_pct": 0.0,
    }


RESULT = build_result(load("generalise.json"))

if __name__ == "__main__":
    for key, value in RESULT.items():
        print(f"{key}: {value}")
