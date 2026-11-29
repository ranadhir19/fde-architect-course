# Adoption context — Meridian Parts (fictional)

Meridian distributes wholesale parts from one warehouse: about
1,200 stock-and-order tasks a week across Dispatch, Billing, and
Field Operations. The assistant built in Phase 2 drafts the stock
check and the order paperwork; a person approves every draft. It
passed shadow and canary in FDE 3.04 and has been live for all
three cohorts for six weeks. All names and counts in this exercise
are fictional composites created for teaching.

A login is not adoption. The counts that matter are in
`adoption.json`: who was active in week 1 and still active in
week 6, and — harder to argue with — what share of week-6 tasks
actually went through the system instead of the spreadsheet and
the phone call it replaced.

## Targets — agreed with the customer before rollout

- **Activation:** at least 60 percent of eligible users active in
  week 1.
- **Sustained use:** at least 50 percent of eligible users active
  in week 6.
- **Workaround rate:** at most 20 percent of week-6 tasks done the
  old way (total tasks minus system tasks, over total tasks).
- **Champion coverage:** at least 80 percent of the needed
  champions trained — a named, trained person in the room where
  the work happens, not a mailing list.

## Leading indicators — the definitions

- A cohort **meets sustained use** when its own week-6 rate is at
  least 50 percent; the headline rate can pass while a cohort is
  being left behind, and the plan is written per cohort.
- **Workaround rate** is the earliest warning: users who route
  around a system in week 6 are not slow adopters, they have
  made a decision. Training does not reverse a decision; a
  workflow change might.
- **Champion coverage** is trained over needed, across all
  cohorts. An untrained seat is a gap, even if the person is
  willing.

## The verdict

- `adopted` when sustained use, workaround, and champion
  coverage all meet their targets.
- `adopted_with_risk` when sustained use meets its target but
  at least one of workaround or champion coverage misses.
- `not_adopted` when sustained use misses its target, whatever
  the other two do.

## Rules of the exercise

- Every number in your plan comes from `adoption.json`,
  computed, not quoted from this page.
- Percentages are rounded to one decimal place.
- Report the headline rate and the per-cohort rates. A plan
  that quotes only the headline is hiding the finding.
