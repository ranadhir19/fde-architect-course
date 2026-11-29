# FDE 3.05 — Incidents at a Customer Site

Phase 3 (Deploy & Land), Layer 7. The system is live, the customer's
users are watching, and something has gone wrong in public. This is a
timed simulation: work it in one sitting, in order, and do not read
`SOLUTION.md` until your postmortem is written.

## The exercise

Aldergrove Health (fictional) runs a patient intake summariser built
in Phase 2. An automated log alert fires at minute 0: intake summaries
may have been emailed outside the customer's environment, and some of
them contain PHI. `incident.json` holds the twelve summary records
from the exposure window and the response milestones. The severity
rules and the deadlines were agreed with the customer **in the
runbook, before any incident** — your job is to apply them exactly as
written, while the clock in the file is running.

1. Read `incident-context.md` — the severity rules, the deadlines,
   and the verdict vocabulary, agreed before the incident.
2. Complete `incident_starter.py` (copy it to `incident.py`) so it
   computes every RESULT value from `incident.json` at run time.
3. Write the customer-facing postmortem in
   `postmortem-template.md`: what happened, the timeline as computed,
   what was preserved before anything was restarted, and what changes
   so this class of leak cannot recur silently.
4. Score yourself against `RUBRIC.md` (24 points) before reading
   `SOLUTION.md`.

## Files

- `incident-context.md` — the engagement, the runbook rules, the
  deadlines.
- `incident.json` — 12 summary records (minute, destination,
  PHI flag) plus the response milestones and the agreed thresholds.
- `incident_starter.py` / `test_incident.py` — starter and grader.
- `postmortem-template.md` — the document you send the customer.
- `RUBRIC.md`, `SOLUTION.md` — grading and the reference answers.
