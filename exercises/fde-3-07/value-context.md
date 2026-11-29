# Value context — Fernholt Logistics (fictional)

Fernholt moves regional freight and bills for it by exception:
most invoices auto-match, and the ones that do not land with a
billing clerk who checks the paperwork by hand. The assistant
built in Phase 2 drafts the exception resolution; a clerk approves
every draft. For eight weeks, half the exception volume ran with
the assistant (the canary) and half ran the old way (the control),
split by invoice number so neither side could pick its work. All
names and counts in this exercise are fictional composites created
for teaching.

## Measurement rules — agreed before the canary started

- **The comparator of record is the concurrent control group.**
  The pre-period baseline is reported for context only. Volumes
  and mix moved during the eight weeks; a before-and-after
  comparison would credit the assistant with the season. Value is
  the canary's delta against the control, measured in the same
  weeks, on the same kind of work.
- **Count only measured deltas.** Two benefits are in the
  headline: handling time (control minutes per item minus canary
  minutes per item, at the agreed loaded cost per hour) and
  avoided rework (the error-rate delta, at the agreed rework cost
  per error). Morale, strategic value, and future optionality are
  not numbers in this exercise and never enter the headline.
- **Costs are all-in for the period:** platform, run costs, and
  the amortised share of the build. A proof that omits the build
  cost is a sales document.
- **A segment that lost money is reported as losing money.** Each
  segment's gross is computed on its own counts. A negative
  segment is carved out of the rollout recommendation — it is
  never averaged away inside a positive headline.
- **Sample floor:** a group below the agreed minimum items makes
  the whole proof `not_proven`, whatever the deltas say.

## The verdict

- `proven` when the net benefit is positive and no segment's
  gross is negative.
- `proven_with_carveout` when the net benefit is positive and at
  least one segment's gross is negative — the value is real, and
  so is the carve-out.
- `not_proven` when the net benefit is zero or negative, or the
  sample floor is missed.

## Rules of the exercise

- Every number in your one-pager comes from `value.json`,
  computed, not quoted from this page.
- Percentages are rounded to one decimal place, the
  benefit-cost ratio to two, money to whole dollars.
- Report the headline and the per-segment grosses. A one-pager
  that quotes only the headline is hiding the finding.
