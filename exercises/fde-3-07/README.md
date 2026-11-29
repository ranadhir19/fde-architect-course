# FDE 3.07 — Proving It Paid

Phase 3 (Deploy & Land), Layer 7. The deployment is live, adopted,
and liked. None of that is proof it paid. This exercise computes
the proof the way a CFO's analyst would check it: against a
concurrent control group, with all-in costs, and with the segment
that lost money reported as losing money.

## The exercise

Fernholt Logistics (fictional), a regional freight carrier, ran
its freight-billing exception assistant as a canary for eight
weeks: half the billing volume used the assistant, half stayed on
the old process as a control. `value.json` holds the baseline, the
two groups, the three segments, the agreed rates, and the period
costs. The measurement rules were agreed with the customer
**before the canary started, in writing** — your job is to apply
them exactly as written, then write the one-pager that carries
the verdict.

1. Read `value-context.md` — the comparator rule, the cost rule,
   the segment rule, and the verdict vocabulary, agreed before
   measurement.
2. Complete `value_starter.py` (copy it to `value.py`) so it
   computes every RESULT value from `value.json` at run time.
3. Write the ROI one-pager in `roi-onepager-template.md`: the
   comparator named, the headline computed, the negative segment
   reported as negative with its carve-out, and the next-period
   decision the numbers support.
4. Score yourself against `RUBRIC.md` (24 points) before reading
   `SOLUTION.md`.

## Files

- `value-context.md` — the engagement, the agreed measurement
  rules, the verdict vocabulary.
- `value.json` — baseline, canary and control groups, three
  segments, agreed rates, and the period costs.
- `value_starter.py` / `test_value.py` — starter and grader.
- `roi-onepager-template.md` — the one-pager a CFO believes.
- `RUBRIC.md`, `SOLUTION.md` — grading and the reference answers.
