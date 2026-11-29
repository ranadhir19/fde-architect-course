# FDE 3.06 — Reference Solution

Computed by the reference `adoption.py` from `adoption.json`;
every value below reproduces exactly.

## RESULT values

- eligible_total: 100
- week1_active_total: 66
- week6_active_total: 51
- activation_pct: 66.0
- sustained_pct: 51.0
- system_tasks_total: 660
- total_tasks_total: 1200
- system_share_pct: 55.0
- workaround_pct: 45.0
- champions_trained_total: 5
- champions_needed_total: 8
- champion_coverage_pct: 62.5
- cohort_sustained_pct: Dispatch 75.0, Billing 36.0,
  Field Operations 34.3
- cohorts_meeting_sustained: 1
- activation_meets_target: True
- sustained_meets_target: True
- workaround_meets_target: False
- champion_meets_target: False
- verdict: adopted_with_risk

## Reading the counts

- The headline passes and the deployment has not landed.
  Sustained use is 51.0 percent — one point above target —
  because Dispatch, at 75.0 percent, carries Billing at
  36.0 and Field Operations at 34.3. Only one cohort of
  three meets the target on its own.
- Activation was never the problem: 66.0 percent in week 1
  beat the 60 percent target. People tried it. The fall
  from 66 to 51 — and in Billing, from 20 active users to
  9 — is a decision made after trying it, which is a
  different diagnosis from never having started.
- The workaround rate is the finding: 45.0 percent of
  week-6 tasks — 540 of 1,200 — were still done the old
  way, against a 20 percent maximum. In Billing only 90
  of 300 tasks went through the system. That is not slow
  adoption; the old workflow is still the real workflow
  there, and the system is an optional extra on top of it.
- Champion coverage is 62.5 percent — 5 of 8 seats. The
  two cohorts failing sustained use are exactly the two
  with untrained champion seats (Billing 1 of 3, Field
  Operations 1 of 2; Dispatch, fully covered, is the one
  cohort that adopted). Correlation in three cohorts is
  not proof — and it is the cheapest hypothesis to test.

## The call

Adopted with risk, in the agreed vocabulary: intervene in
Billing first — its workaround rate is the worst in the
building and its champion gap is the largest — with a
workflow change (the old spreadsheet stops being a valid
submission route for the tasks the system covers, with the
champion in the room for the first two weeks), the two
untrained Billing champion seats filled, and the weekly
workaround rate as the leading indicator, with the next
intervention triggered if it has not fallen below 35
percent within three weeks.
