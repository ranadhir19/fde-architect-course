# FDE 3.08 — Reference Solution

Computed by the reference `audit.py` from `audit.json`;
every value below reproduces exactly.

## RESULT values

- areas_audited: 14
- broken: 6
- unloved: 3
- sound: 5
- critical_broken: 3
- broken_by_layer: data 2, prompt 1, evaluation 2,
  integration 1
- core_broken: 0
- complaints_total: 48
- complaints_reproduced: 19
- complaints_not_reproduced: 22
- complaints_duplicate: 7
- reproduced_pct: 39.6
- fresh_eval_questions: 200
- fresh_eval_correct: 164
- core_accuracy_pct: 82.0
- core_pass: True
- repair_cost_usd: 38000
- rebuild_cost_usd: 140000
- repair_cost_pct_of_rebuild: 27.1
- repair_weeks: 5
- rebuild_weeks: 16
- verdict: repair

## Reading the counts

- The system is broken exactly where inherited systems
  usually are: at the edges, not the centre. Six of
  fourteen areas are broken — the manuals sync that
  stopped six weeks ago (critical), the chunking that
  splits specification tables mid-row, the undocumented
  prompt with no refusal instruction, the stale inherited
  eval set (critical), the drift monitoring that was
  never there, and the scheduler cron nobody owns
  (critical). Every one of them sits in a replaceable
  layer: data, prompt, evaluation, integration. None
  sits in the core.
- The core, measured properly, is sound. The inherited
  eval set could not say so — it is one of the critical
  broken areas, still grading against retired manuals —
  so the audit wrote 200 fresh questions from current
  manuals. The retrieval core answered 164 correctly:
  82.0 percent against the agreed 75 minimum. That
  measurement, not the system's reputation, is what the
  verdict stands on.
- The room's story is partly true, and the memo says
  which part. Of 48 logged complaints, 19 reproduced —
  39.6 percent — and they map to the broken areas. The
  other 29 did not reproduce or were duplicates, and
  three audited areas are unloved rather than broken:
  prompt changes that were versioned but never
  announced, latency inside its agreed threshold but
  judged against the incident, a feedback button that
  works into a loop nobody believes closes. Those are
  communication and process fixes, and pretending they
  are system defects would waste the repair budget the
  criticals need.
- Five areas are sound, and the memo lists them.
  Retrieval, citations, access control, audit logging,
  and human escalation were examined and measured clean.
  They are in the memo because the next audit's broken
  lines will be believed in proportion to this audit's
  sound ones.

## The call

Repair, in the agreed vocabulary: no retire or rebuild
rule fired — the core passes its minimum, no critical
broken area sits in the core layer, and repair costs
38,000 dollars over five weeks, 27.1 percent of the
140,000-dollar, sixteen-week rebuild. The repair fixes
the three criticals first, in evidence order: restart
and own the manuals sync, rebuild the eval set from
current manuals with a drift check attached, and give
the scheduler a named owner with a failure alarm. Then
the majors, then the unloved lines' communication fixes,
then re-launch — with the audit memo, not the vendor's
history, as the document leadership judges.
