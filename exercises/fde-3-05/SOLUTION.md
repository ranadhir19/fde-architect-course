# FDE 3.05 — Reference Solution

Computed by the reference `incident.py` from `incident.json`;
every value below reproduces exactly.

## RESULT values

- records_total: 12
- phi_records: 6
- external_phi_records: 3 — records 3, 6, 9
- internal_phi_records: 3
- first_external_phi_minute: -38
- detection_lag_minutes: 38
- exposure_window_minutes: 85
- time_to_contain_minutes: 47
- notification_minutes: 185
- severity: SEV1
- containment_within_deadline: True
- notification_within_deadline: True
- verdict: contained_and_notified

## Reading the timeline

- The leak did not start at detection. The first summary
  containing PHI left the environment at minute −38; the
  alert fired 38 minutes later. The exposure window is
  therefore 85 minutes — first external PHI to containment
  at minute 47 — and the postmortem reports the lag as its
  own number, because the corrective action for a lag
  (destination alerting) is different from the corrective
  action for a leak (destination checks).
- Record 9 left at minute 6, after detection: containment
  is a race run while the incident is already public inside
  the customer's building. Forty-seven minutes is inside
  the 60-minute deadline — and it is not a comfortable
  number, which the postmortem says plainly.
- Six of the twelve records contain PHI, but severity is
  SEV1 on the three external ones alone. The three internal
  PHI records still count in the total the customer is
  notified with: 6 involved, 3 exposed — both numbers, in
  that order, in the notification.
- Notification at minute 185 is inside the 240-minute
  deadline, and it carried the computed counts. A faster
  notification with estimated counts would have failed the
  runbook's purpose even while beating its clock.
- Service was restored at minute 320, after evidence
  preservation — the order is part of the verdict, not a
  detail.

## The call

Contained and notified, in the runbook's vocabulary: the
leaking relay disabled at minute 47, the customer notified
with computed counts at minute 185, evidence preserved
before the minute-320 restore — with the 38-minute
detection lag logged as the incident's second finding and
destination alerting as its corrective action.
