# FDE 3.04 — Reference Solution

Computed by the reference `rollout.py` from `rollout.json`; every
value below reproduces exactly.

## RESULT values

- days_total: 14
- shadow_days: 4
- canary_days: 10
- clean_count: 10 — days 1, 2, 3, 4, 5, 6, 8, 10, 13, 14
- hold_count: 2 — days 7, 12
- kill_count: 2 — days 9, 11
- first_kill_day: 9
- max_error_delta: 3.1 (day 11)
- mean_override_canary: 25.4
- verdict: rollback

## Reading the days

- Day 7 is a hold, not a kill: the error delta is 0.3, but the
  override rate is 34 percent — dispatchers are rejecting the
  suggestions. That is an adoption signal, not an accuracy
  failure, and the plan treats it differently.
- Day 9 is the first kill: delta 2.6 against a 2.0 threshold.
  Under the agreed rules the canary reverts that day. Days 10–14
  in the file are the record of what the metrics would have
  shown; in the engagement they are evidence for the
  investigation, not permission to have kept running.
- Day 11's delta of 3.1 is the maximum — the failure was
  growing, not noise settling.
- Day 12 is a hold on latency alone (p95 2,700 ms): a second,
  independent problem the rollback investigation must not
  merge into the accuracy story.
- The mean canary override of 25.4 percent sits under the 30
  percent hold line — and it does not rescue the verdict. The
  kill rule is daily and per-day; no average outranks it.

## The call

Rollback, in the agreed vocabulary, owned by the rollout lead,
executed the day the first kill fired — with the day-7 hold and
the day-12 latency hold logged as separate findings for the
next canary proposal.
