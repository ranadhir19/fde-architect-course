"""Starter for FDE 3.05. Copy to incident.py and complete it.

Compute every value from the delivered file at run time.
The grader imports RESULT from your incident.py; accuracy
is scored against SOLUTION.md with RUBRIC.md.

The scoring is specified exactly, so packs reproduce:
  - incident.json holds twelve records, each with id,
    minute (from detection at minute 0), destination
    ("internal" or "external") and contains_phi; plus the
    response milestones (detected, contained,
    customer_notified, service_restored) and the agreed
    thresholds.
  - Severity: "SEV1" when at least one PHI record went
    external; "SEV2" when PHI records exist but none went
    external; otherwise "SEV3".
  - first_external_phi_minute is the earliest minute among
    external PHI records, or None when there are none.
  - detection_lag_minutes is detected minus that first
    minute; exposure_window_minutes is contained minus
    that first minute.
  - time_to_contain_minutes and notification_minutes are
    measured from detection (minute 0).
  - Verdict: "contained_and_notified" when both deadlines
    were met; "contained_late_notification" when only
    containment met its deadline; otherwise "uncontained".
  - ID lists are sorted ascending.
"""
import json
from pathlib import Path

HERE = Path(__file__).parent


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def build_result(data):
    # Replace each placeholder with a computed value.
    return {
        "records_total": 0,
        "phi_records": 0,
        "external_phi_records": 0,
        "internal_phi_records": 0,
        "external_phi_ids": [],
        "first_external_phi_minute": None,
        "detection_lag_minutes": 0,
        "exposure_window_minutes": 0,
        "time_to_contain_minutes": 0,
        "notification_minutes": 0,
        "severity": "",               # per the runbook rules
        "containment_within_deadline": False,
        "notification_within_deadline": False,
        "verdict": "",                # per the verdict rules
    }


RESULT = build_result(load("incident.json"))

if __name__ == "__main__":
    for key, value in RESULT.items():
        print(f"{key}: {value}")
