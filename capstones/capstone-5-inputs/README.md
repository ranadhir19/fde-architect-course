# Capstone 5 — Provided inputs (all fictional, all synthetic)

The customer is Halloway and Frost, a fictional regional
insurance broker invented for this course. This capstone is
the graduation exercise: a timed simulation of a real
Forward Deployed Engineer take-home, run under the time
discipline in `the-brief.md`. Every file here was generated
for this course; no real customer data exists in this pack.

| File | What it is |
|---|---|
| `the-brief.md` | The take-home brief itself: the customer's ask, the time discipline, the deliverables, and the rubric you self-score against |
| `claims.csv` | One year of claims intake: 1,200 rows across four channels, as the broker's three legacy systems exported them |
| `intake-rules.md` | The broker's intake rules as the operations lead states them: routing, service levels, and the decisions no system may make |
| `panel-notes.md` | What the hiring panel grades, and the failure modes it has seen before. Read it before you start, not after |
| `constraint-injection.md` | The change injection. Sealed: it lands at the midpoint of your attempt window — opening it early is reading the exam's second half first |

## What is wrong with the data (the shape, not the map)

You are told the shape of the mess, because a candidate is
told the shape by the brief. Finding the instances, and
deciding what each one does to your design, is the work:

- **Three systems, three vocabularies.** The claim type
  arrives in 18 raw spellings that name 6 real types. Any
  count, route, or eval built on the raw strings is
  measuring the spelling, not the claim.
- **Some claims arrived twice.** 36 rows are exact copies
  of another row on every field except the claim id —
  resubmissions the intake never reconciled. Triage that
  counts them twice overstates demand and can route the
  same household to two handlers.
- **The calendar changes format.** Rows received from
  September onward are dated day-first; the earlier rows
  are ISO. A parse that assumes one format silently
  misreads a third of the year.
- **Fields the form promised are missing.** 48 rows carry
  no claim type at all, 30 carry no description, and 18
  carry an amount of zero. Each absence needs a designed
  path — a queue, a question back to the claimant, a human
  — not a default value invented by your code.
- **One signal covers one channel only.** The email
  priority flag exists on the 417 email rows and nowhere
  else. A triage rule that leans on it has silently made
  email claimants more visible than phone, web, and
  walk-in claimants. What the flag is worth, and what
  happens to your design if it disappears, is part of the
  exercise — see the sealed injection.

## Headline numbers you should reproduce before you build

- Intake, one year: 1,200 rows — email 417, web 333,
  phone 298, walk-in 152.
- Claim types: 6 canonical types behind 18 raw spellings;
  48 rows with the type blank.
- Duplicates: 36 rows beyond the first copy, exact on
  every field except claim id — 1,164 distinct claims.
- Dates: 800 rows ISO format, 400 rows day-first (all
  received September to December).
- Missing content: 30 rows with an empty description;
  18 rows with an amount claimed of zero.
- Email priority flag: present on all 417 email rows,
  211 of them flagged Y; absent by construction on the
  other 783 rows.
- Amounts above the senior-handler threshold in the
  intake rules (25,000): 106 rows.

Your attempt starts here: reproduce these counts from the
file, state what each defect does to a triage design, and
only then open the brief's build window.

## Generation note

The CSV was generated with a fixed seed (20261130) so the
dataset is identical for every learner and every count
above is reproducible. The realism target is the
*structure* of a take-home dataset — legacy vocabularies,
unreconciled resubmissions, a mid-year format change, a
channel-bound signal — not literary variety.
