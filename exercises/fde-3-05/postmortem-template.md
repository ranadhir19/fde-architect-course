# Postmortem — Aldergrove Health intake summariser incident

## What happened, in one paragraph

- The system, the failure, and the impact, in plain words
  a clinic director can act on:

## The timeline, as computed

- First external PHI record (minute):
- Detection (minute 0) — detection lag:
- Containment (minute): — against the deadline of:
- Customer notification (minute): — against the deadline of:
- Service restored (minute):
- Exposure window (minutes):

## The counts

- Records in the window:
- Records containing PHI:
- Of those, external:
- Severity, and the runbook rule that sets it:
- Verdict, in the runbook vocabulary:

## Evidence, preserved before any restart

- What was preserved, where, and by whom:
- What was deliberately NOT restarted until preservation
  was confirmed:

## What the customer was told, and when

- The notification, with the counts it carried:

## What changes so this class cannot recur silently

- The instance fix:
- The class fix (every integration change, not only this one):
- The detection fix (the lag, addressed as its own finding):
