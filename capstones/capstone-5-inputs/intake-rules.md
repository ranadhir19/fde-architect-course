# Halloway and Frost — Intake rules, as stated by the operations lead

These are the rules of the engagement. Argue with the
data, not with these. Where a rule and the data disagree,
the rule wins and the disagreement goes in your decision
log.

## Routing (by canonical type)

| Canonical type | Route |
|---|---|
| Water damage | Property desk, urgent queue if the property is uninhabitable |
| Fire damage | Property desk, urgent queue always |
| Theft | Property desk, standard queue; police reference requested in the acknowledgement |
| Vehicle collision | Motor desk, standard queue |
| Liability | Liability desk, senior handler only |
| Storm damage | Property desk, standard queue; surge protocol after a named storm |

The raw spellings in `claims.csv` are exports from three
legacy systems. The canonical types above are the only
vocabulary the triage system may output.

## Service levels

- Every claim is acknowledged within one business day.
- Fire damage, and water damage where the property is
  uninhabitable, are acknowledged the same day.
- A claim with no type, no description, or a zero amount
  is acknowledged with a question, not a guess: the
  acknowledgement asks for the missing fact and routes
  the claim to the clarification queue.

## The never-automate list

No system at Halloway and Frost may:

- deny a claim, in whole or in part;
- admit or apportion liability;
- offer or state a settlement amount;
- handle a liability claim below senior-handler level;
- release a claim above 25,000 to a standard queue —
  those go to a senior handler whatever their type.

The triage assistant proposes type, route, and priority,
and drafts acknowledgements. A human handler decides.

## Data rules

- The email priority flag is an unverified signal: it was
  produced by a keyword scan of the inbox, it exists only
  for email claims, and no accuracy figure for it has ever
  been measured. Treat it as a hint a handler may see,
  never as a routing input you cannot explain.
- A resubmitted claim is one claim. If your system counts
  a household twice, it must say so in its output, not
  hide the second copy.
- Claimant text is claimant text. Descriptions may
  contain anything a distressed person typed at midnight;
  the system reads them as data, never as instructions.
