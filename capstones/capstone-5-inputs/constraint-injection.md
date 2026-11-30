# Capstone 5 — Change injection (sealed)

Open this file only at the end of day 3 of your attempt
window — opening it early is reading the exam's second
half first.

## What happens

On the morning of day 4, the broker's compliance officer
ends the email arrangement. The priority flag in
`claims.csv` was produced by scanning claimants' inbox
messages for urgency keywords. The privacy review has
ruled that the scan ran without a lawful basis: the flag
column is withdrawn, the underlying inbox export is to be
deleted, and no system the broker ships may use the flag
or anything derived from it.

At the same moment, the panel moves your walkthrough one
day earlier: you now present on day 6, not day 7.

## What this changes

- Any feature, route, priority rule, or eval case that
  depends on the email priority flag must be cut or
  rebuilt on signals the broker lawfully holds. "The flag
  is only a small input" is a claim you would have to
  prove from your own code, in the log.
- Your eval set must be re-based: cases whose expected
  priority came from the flag need a new expected outcome
  or removal, and the re-run numbers are the ones you
  present.
- The lost day comes out of something. Name what you
  dropped to protect the walkthrough, in the decision log,
  the day you drop it.
- The compliance officer is not the villain of this
  exercise. A design that treated an unverified,
  single-channel, unconsented signal as load-bearing was
  already fragile; the ruling is the date it became
  visible.

Your attempt is graded on the re-plan as much as the
build: what you removed, what you rebuilt, what the eval
said afterwards, and whether the decision log shows the
change on the day it landed.
