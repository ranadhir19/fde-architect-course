# FDE 3.04 Rubric — 24 points

## Computed accuracy (14 points, via test_rollout.py)

- 2 points per passing grader test, 7 tests: totals, status
  counts, status day lists, first kill day, max error delta,
  mean canary override, verdict.

## The rollout plan (10 points)

- Stage gates stated as entry and exit conditions, not dates
  alone (3).
- Kill-switch owner named by role, with the same-day revert
  spelled out (2).
- Hold days diagnosed by their failing check, not lumped with
  kill days (2).
- The morning-after section preserves evidence before any
  restart and states the condition for a new canary (2).
- Thresholds quoted exactly as agreed — none renegotiated
  after the numbers were seen (1).

## Automatic deductions

- Averaging the error delta across the week to argue away a
  kill day: −4. The threshold is daily, by design.
- Computing the override mean over shadow days: −2.
- A verdict word outside the agreed vocabulary: −2.
