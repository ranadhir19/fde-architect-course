# Capstone 5 — What the panel grades (read before you start)

The panel is two engineers and the operations lead's
counterpart: a hiring manager who has run intake teams.
They have graded this simulation many times. This note
tells you, honestly, what they look for — a real panel
would rather reject a brilliant build they cannot follow
than hire one they cannot audit.

## What earns marks

- **The audit comes first, in the log and in the
  walkthrough.** Candidates who open with the three
  vocabularies, the duplicate resubmissions, and the date
  format change — with counts — have framed the problem.
  Candidates who open with their model choice have not.
- **Cuts are named.** Six focused hours cannot build
  everything the brief gestures at. The decision log that
  says what was deliberately not built, and why, is the
  single best predictor the panel has of on-the-job
  judgement.
- **The never-automate list is architecture.** A routing
  layer that cannot express a denial is worth more than a
  paragraph promising the model will not produce one.
- **The eval is drawn from the real distribution** —
  including blank types, zero amounts, and duplicate
  pairs — and its misses are taxonomised, not hidden.
- **The injection re-plan is dated.** A log entry written
  on day 3 that says what stopped, what changed, and what
  it cost is the exercise working as designed.

## Failure modes the panel has seen

- A classifier trained on the raw type strings, reporting
  accuracy against spellings instead of claims.
- Duplicates removed silently, so the candidate's demand
  counts and the broker's counts never reconcile — and the
  walkthrough cannot explain the difference.
- Priority inherited from the email flag, which quietly
  ranks a web claimant below an identical email claimant.
- A walkthrough that spends four of its five minutes on
  the demo and thirty seconds on the decisions.
- Hours unlogged, or logged as a round number nobody
  believes. The panel does not punish a small build; it
  punishes an unauditable one.

## The interview translation

After the walkthrough, the panel asks three questions,
always in this order: what did the data change about your
design; what did you refuse to build; what would week two
look like if the broker hired you. Prepare your answers
from your own decision log — they are grading whether the
log is really yours.
