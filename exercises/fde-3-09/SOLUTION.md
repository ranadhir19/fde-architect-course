# FDE 3.09 — Reference Solution

Computed by the reference `generalise.py` from
`generalise.json`; every value below reproduces exactly.

## RESULT values

- candidates_total: 12
- absorb: 7
- keep_custom: 3
- retire: 2
- absorb_by_layer: integration 3, data 1, evaluation 2,
  adoption 1
- absorb_names: SFTP drop reconciler with manifest
  check; Customer policy-document chunker; Eval gate for
  release candidates; Legacy identifier scrubber for
  logs; Shadow-mode comparison harness; Kill-switch and
  rollback drill kit; Walkthrough evidence pack generator
- retire_names: Single-customer rota import (night
  shift); One-off spreadsheet macro bridge
- maintenance_total_hours: 645
- absorb_maintenance_hours: 275
- keep_custom_maintenance_hours: 70
- retire_maintenance_hours: 300
- customers_covered_by_absorb: 29
- mean_eval_absorb_pct: 83.4

## Reading the counts

- Seven of the twelve capabilities earn absorption, and
  they are the unglamorous ones: the reconciler, the
  chunker, the eval gate, the identifier scrubber, the
  shadow harness, the kill-switch kit, and the evidence
  pack generator. Together they cover 29 customer-uses
  and carry a mean eval pass rate of 83.4 percent — the
  product inherits measured capabilities, not demos.
  Sequenced by reach, the eval gate (6 customers) is
  built first and the reconciler (5) second.
- Three stay custom, each for a named reason. The
  returns-policy rule pack is customer-specific by
  construction — its 92 percent eval is exactly why it
  stays: it encodes Cedarbrook's policy, and no other
  customer's. The sponsor dashboard skin is
  customer-specific and below the eval minimum besides.
  The tone template is customer-specific and cheap; it
  earns its 15 hours where it is.
- Two retire, and they are the maintenance story of the
  whole review: 300 of the 645 annual hours — nearly
  half the estate's upkeep — sit on two single-customer
  bridges. The rota import is replaced by the absorbed
  reconciler's scheduled-drop pattern; the spreadsheet
  macro bridge is replaced by the same drop, and the
  memo says so, so retiring them costs Cedarbrook
  nothing it still uses.
- What stays custom is not a failure of the review. The
  generalisation memo's credibility with the product
  team comes from the lines it refused to promote: a
  review that absorbs everything teaches the product
  team to discount the absorb list entirely.

## The call

Absorb seven, in reach order, starting with the eval
gate; keep three custom with their reasons on the page;
retire two bridges against named replacements and
release 300 maintenance hours a year. That is the
staff-layer deliverable: one customer's engagement,
converted by agreed rules into the product's next
features — and into the hours to build them.
