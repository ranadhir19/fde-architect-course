# Rollout context — Northline Logistics (fictional)

Northline runs a shipment exception desk: about 250 exception tickets a
day, handled by twelve dispatchers. The triage assistant built in
Phase 2 suggests a category and a first action for each ticket. This
exercise covers its first fourteen days live: days 1–4 in shadow mode
(the assistant scores every ticket, dispatchers never see it), days
5–14 as a 5 percent canary (one dispatcher team works from its
suggestions; a matched control team works as before).

## Thresholds — agreed before day one, not after

- **Kill:** on any day, the canary error rate exceeds the control
  error rate by more than 2.0 points. A kill day means the rollout
  stops and the canary reverts the same day; the metric is not
  averaged away across the week.
- **Hold:** the override rate (dispatchers rejecting the suggestion)
  exceeds 30 percent, or p95 latency exceeds 2,500 ms. A hold day
  freezes promotion to the next stage while the cause is found.
- A day's status is the **first** failing check, in this order:
  kill, then hold, otherwise clean.

## The verdict

- `rollback` when at least one kill day occurred.
- `hold_at_canary` when there is no kill day but at least one hold.
- `promote` when every day is clean.

## Rules of the exercise

- Every number in your plan comes from `rollout.json`, computed, not
  quoted from this page.
- The mean override rate is computed over canary days only (shadow
  days have no user to override).
- Error deltas are rounded to one decimal place before comparison,
  so floating point never decides a kill.
