# Northgate Fabrication — The inherited system, as handed over

Northgate Fabrication is a fictional manufacturer invented for
this course (press lines, hydraulics, and electrical assembly).
Its shop-floor knowledge assistant was built by a previous
vendor and has been live for fourteen months. It answers
maintenance and procedure questions from the equipment manuals.
Every fact below is part of the handover you receive on day
one. Nobody at Northgate can add to it: the sponsor who bought
the system has left, and the vendor's engagement ended eleven
months ago.

## What the system is

- A retrieval assistant over the equipment manuals for six
  areas: torque procedures, lockout and tagout, press
  maintenance, hydraulics, electrical panels, and quality
  inspection.
- The manuals are the source of truth. They are revised by the
  engineering office: revision C was current at launch,
  revision D was issued in week 9 of the production log, and
  revision E was issued in week 17.
- A scheduled sync job was supposed to re-index the manuals
  after every revision. The job is a cron entry on a shared
  server. Nobody at Northgate owns it, nobody can say when it
  last ran successfully, and its failure mode is silence: no
  alert fires when it fails.
- The prompts exist in three versions. Version 1 is written
  down in an internal wiki page. Versions 2 and 3 were changed
  in production by the vendor and are documented nowhere;
  which version is live is part of what your audit must
  establish from behaviour, not from documents.
- The evaluation set shipped with the system at launch:
  120 questions, graded against the manuals as they stood at
  launch. It has not been revised since. Its last run is in
  `inherited-eval.csv`, and its headline pass rate is the
  number leadership quotes.

## Incident history (as recorded)

| When | What happened | What was done |
|---|---|---|
| Launch | Assistant goes live on revision C manuals | Launch eval passes; no baseline of manual-search time was taken |
| Week 9 | Manuals move to revision D | No record of a re-index; no announcement to users |
| Week 12 | A technician follows a superseded torque value; a joint fails inspection and is reworked | Logged as a user error; the assistant's answer was never checked |
| Week 17 | Manuals move to revision E | No record of a re-index |
| Week 20 | Two line stoppages where crews waited on answers, then searched the manuals themselves | Logged as a performance complaint; no investigation |
| Week 24 | You are engaged | The audit starts here |

## What you are told in the room

- "The eval says 92.5 percent. The system is fine; the users
  just do not trust it." (Leadership, quoting the inherited
  eval's last run.)
- "We stopped asking it in September. The binder is slower but
  it is right." (A shift lead, in the corridor.)
- "Do not make us look stupid for buying it." (The operations
  manager who inherited the contract.)

All three statements are evidence. None of them is a finding.
Your audit decides which parts of each survive contact with
the files in this pack.
