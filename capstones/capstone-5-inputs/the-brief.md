# Capstone 5 — The take-home brief (Halloway and Frost)

This is the brief as the hiring panel issues it. It is
modelled on documented Forward Deployed Engineer take-home
processes at the labs: roughly one week of calendar time, a
few focused hours of build time, graded on customer
framing, the decision log, and a small eval set — where a
documented 70 percent beats an undocumented 100 percent.

## The customer

Halloway and Frost is a regional insurance broker taking
about 1,200 claims a year across email, phone, web, and
walk-in channels. Intake is the bottleneck: claims arrive
in three legacy vocabularies, sit in one shared queue, and
are routed by whoever opens them first. The operations
lead wants a triage assistant that reads each incoming
claim, proposes its canonical type, its route, and its
priority, and drafts the acknowledgement the claimant
receives. A human handler makes every decision that
matters — see the never-automate list in `intake-rules.md`.

## Your task

Design and build the triage system against the year of
intake data in `claims.csv`, under the rules in
`intake-rules.md`. The data is the customer's reality, not
a cleaned benchmark: interrogate it before you model
anything, and let what you find change the design.

## Time discipline (this is part of the grade)

- **Window:** 7 calendar days from the moment you open
  this brief.
- **Build budget:** about 6 focused hours. Log your hours
  honestly in `DECISIONS.md`; a solution that needed 20
  unlogged hours has failed the simulation even if the
  code works.
- **Midpoint:** at the end of day 3, open
  `constraint-injection.md`. One constraint in this brief
  tightens for every candidate at the same moment. How you
  re-plan is graded.
- **Walkthrough:** record at most 5 minutes. Rehearse it
  the way you would for a real panel: framing first, the
  system second, the numbers last.

## Deliverables

1. **Working code** for the triage system, runnable from
   a clean checkout, with the data audit as a script —
   not a notebook you once ran.
2. **A running app** a handler could touch: submit a
   claim, see the proposed type, route, and priority, and
   the drafted acknowledgement.
3. **`DECISIONS.md`** — your framing, your cuts, and your
   trade-offs: what the data audit found, what you built
   first and why, what you refused to automate, and what
   the midpoint injection changed.
4. **An eval set of at least 40 cases** drawn from the
   provided data, with results: canonical-type accuracy,
   routing agreement with the intake rules, and the
   failure taxonomy for the cases you miss.
5. **A rollout sketch** — shadow mode first, the metric
   that would stop the rollout, and who at Halloway and
   Frost signs each stage.
6. **The recorded walkthrough** (at most 5 minutes).

## Rubric (self-score before you watch the reference)

| Area | Weight | What earns it |
|---|---|---|
| Customer framing | 25 percent | The audit's findings drive the design; the never-automate list is honoured in the architecture, not in a disclaimer |
| Decision log | 25 percent | Cuts and trade-offs are named with reasons; the injection re-plan is logged the day it lands, not reconstructed later |
| Working system | 25 percent | It runs from a clean checkout, handles every planted defect by design, and never decides a claim |
| Eval set | 15 percent | At least 40 cases from the real distribution, misses taxonomised, numbers reproducible from the shipped code |
| Walkthrough | 10 percent | Five minutes, framing first; a non-engineer at the broker could repeat your argument back |

## Automatic fails

- The system denies, admits liability for, or settles any
  claim — those decisions are human, by the intake rules.
- Duplicates are silently merged or silently double
  counted; either way, the choice must be visible in the
  log and the counts.
- The eval set is built only from rows the system already
  handles well.
- The injection is opened before day 3, or its re-plan is
  missing from `DECISIONS.md`.

Score yourself against this rubric before you watch the
reference walkthrough. The gap between your score and the
reference is the last lesson of the course.
