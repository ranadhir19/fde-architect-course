# FDE 3.05 Rubric — 24 points

## Computed accuracy (14 points, via test_incident.py)

- 2 points per passing grader test, 7 tests: totals, PHI
  split, first-external-PHI and exposure window, severity,
  containment, notification, verdict.

## The postmortem (10 points)

- Timeline stated as computed minutes from detection, with
  the detection lag reported, not hidden (3).
- Severity justified by the runbook rule it satisfies, in
  the runbook's own vocabulary (2).
- Evidence preservation stated before any restart, naming
  what was preserved (2).
- The customer notification described with its computed
  counts and its deadline result (2).
- Corrective actions address the class (destination checks
  on every integration change), not only this instance (1).

## Automatic deductions

- Measuring the exposure window from detection instead of
  from the first external PHI record: −4. The leak did not
  start when you noticed it.
- Dropping internal PHI records from the PHI total: −2.
- A severity or verdict word outside the runbook
  vocabulary: −2.
- Restarting the service before evidence preservation is
  described: −3.
