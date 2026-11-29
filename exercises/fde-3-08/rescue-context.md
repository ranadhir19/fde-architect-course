# Rescue context — Calloway Manufacturing (fictional)

Calloway makes industrial pumps. Its machinists and field
technicians answer supplier questions — torque specs, seal
compatibility, superseded part numbers — from several hundred
supplier manuals. A vendor built them a search assistant over
those manuals eighteen months ago. The vendor's contract
ended, the Calloway sponsor who bought the system has left,
and the assistant has been drifting ever since: the manuals
kept changing, the system did not, and the users quietly went
back to phoning the senior technician. Leadership's question
is not "is it good?" — it is "repair it, rebuild it, or
retire it, and show your working." All names and counts in
this exercise are fictional composites created for teaching.

## Audit rules — agreed before the audit started

- **Audit before you touch.** Nothing is fixed, tuned, or
  re-prompted during the audit. A rescue that starts by
  changing things destroys the evidence it was hired to
  produce — and when something later improves, nobody can
  say why.
- **Every audited area gets exactly one disposition.**
  `broken`: a defect, reproduced during the audit, with
  evidence. `unloved`: the area works as measured, and the
  distrust aimed at it traces to history, silence, or an
  incident — not to current behaviour. `sound`: examined,
  measured, no defect and no live distrust. A complaint is
  not a defect; a defect nobody complained about is still
  broken.
- **Complaints are triaged, not counted as findings.** Each
  logged complaint is `reproduced` (the audit could make the
  reported behaviour happen), `not_reproduced` (it could
  not, on current behaviour), or `duplicate` (the same report
  filed again). The reproduced share is the trust signal:
  it says how much of the room's story is still true.
- **The core is measured on a fresh eval.** The inherited
  eval set is itself an audited area and may be broken, so
  it cannot grade the core. The audit wrote 200 fresh
  questions from current manuals, ran them once, and counted
  correct answers. That accuracy — against the agreed
  minimum — is the core measurement of record.
- **The options are costed before the call.** Repair and
  rebuild each carry an all-in cost and a duration, estimated
  during the audit. The call compares them; it does not
  discover them afterwards.

## The decision rules

- `retire` when the core accuracy is below half the agreed
  minimum — the system is not a degraded asset, it is a
  liability with a login page.
- `rebuild` when the core accuracy is below the agreed
  minimum, or any critical broken area sits in the core
  layer, or the repair cost exceeds the agreed maximum
  share of the rebuild cost — repair would be good money
  after a bad core.
- `repair` otherwise: the core measures sound, every broken
  area sits in a replaceable layer, and repair is the
  cheaper honest option. Repair still fixes every critical
  broken area before any re-launch; `repair` is a verdict
  about the core, not permission to leave criticals open.

## Rules of the exercise

- Every number in your memo comes from `audit.json`,
  computed, not quoted from this page.
- Percentages are rounded to one decimal place, money to
  whole dollars.
- Report all three dispositions. A memo that lists only the
  broken areas teaches leadership to distrust the next audit;
  the sound and unloved lines are what make the broken
  lines believable.
- The memo tells the truth without burying the predecessor:
  defects are stated with their evidence, and nothing is
  attributed to a person or a vendor's competence — the
  record does not grade people, and neither do you.
