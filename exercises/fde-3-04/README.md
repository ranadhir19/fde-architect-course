# FDE 3.04 — Rollout Engineering

Phase 3 (Deploy & Land), Layer 7. The build works. Now it has to survive
contact with real users, in stages, with the exits marked before anyone
enters.

## The exercise

Northline Logistics (fictional) is rolling out its shipment exception
triage assistant: four days in shadow mode, then a 5 percent canary.
`rollout.json` holds fourteen days of paired canary/control metrics.
The kill and hold thresholds were agreed with the customer **before**
the first day ran — your job is to apply them exactly as written, not
to renegotiate them after seeing the numbers.

1. Read `rollout-context.md` — the thresholds and the status rules,
   agreed before any day was scored.
2. Complete `rollout_starter.py` (copy it to `rollout.py`) so it
   computes every RESULT value from `rollout.json` at run time.
3. Write the rollout plan and the rollback call in
   `rollout-plan-template.md`: the stage gates, the kill-switch owner,
   and what happens on the morning after the verdict.
4. Score yourself against `RUBRIC.md` (24 points) before reading
   `SOLUTION.md`.

## Files

- `rollout-context.md` — the engagement, the thresholds, the rules.
- `rollout.json` — 14 days: stage, canary/control error rates,
  override rate, p95 latency, ticket volume.
- `rollout_starter.py` / `test_rollout.py` — starter and grader.
- `rollout-plan-template.md` — the plan you hand the customer.
- `RUBRIC.md`, `SOLUTION.md` — grading and the reference answers.
