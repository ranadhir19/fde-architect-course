# Incident context — Aldergrove Health (fictional)

Aldergrove runs a clinic network: about 400 patient intakes a day.
The intake summariser built in Phase 2 reads each intake form and
emails a one-paragraph summary to the care team. The integration was
configured with an external mailing relay during a network change;
nobody re-checked the destination list afterwards. All names and
records in this exercise are fictional composites created for
teaching; no real patient data is used anywhere in this course.

Minutes in `incident.json` are counted from detection: the automated
log alert fired at minute 0. Negative minutes are records sent
before anyone knew.

## Severity — from the runbook, agreed before the incident

- **SEV1:** at least one record containing PHI left the customer's
  environment (destination external).
- **SEV2:** PHI was handled beyond its authorised internal route,
  but no PHI record left the environment.
- **SEV3:** no record containing PHI was involved.

## Deadlines — from the same runbook page

- **Containment:** for a SEV1, the leaking path is disabled within
  60 minutes of detection.
- **Customer notification:** the customer's named incident contact
  is notified within 240 minutes of detection, with the computed
  counts — not with an estimate.
- Evidence is preserved **before** any service is restarted; a
  restore that overwrites the log is a second incident, not a fix.

## The verdict

- `contained_and_notified` when containment and notification both
  met their deadlines.
- `contained_late_notification` when containment met its deadline
  but notification did not.
- `uncontained` when containment missed its deadline, whatever
  notification did.

## Rules of the exercise

- Every number in your postmortem comes from `incident.json`,
  computed, not quoted from this page.
- The exposure window runs from the first external PHI record to
  containment — not from detection. Detection lag is reported
  separately, and it is reported, not hidden.
- Internal PHI records count in the PHI total. A record does not
  stop containing PHI because it stayed inside.
