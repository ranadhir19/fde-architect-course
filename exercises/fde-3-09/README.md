# FDE 3.09 — Generalise: Bespoke to Product

Phase 3 (Deploy & Land), Layer 8. The engagement worked.
Now comes the staff-layer question: which of the things you
built for one customer should the product absorb for every
customer, which stay custom, and which should retire before
their maintenance eats the team? This exercise runs that
review the way it should be run: agreed rules first, every
candidate classified by the rules and not by who built it,
and a generalisation memo a product team can act on.

## The exercise

Cedarbrook Home Goods (fictional) is six months into its
support triage deployment. `generalise.json` holds the
review's raw record: twelve candidate capabilities built
during the engagement, each with the customers who would
use it, whether it depends on Cedarbrook-specific data or
rules, its eval pass rate, and its annual maintenance
cost in hours. The classification rules were agreed with
the product team **before the review started, in
writing** — your job is to apply them exactly as written,
then write the memo that carries the calls.

1. Read `generalisation-context.md` — the engagement, the
   classification vocabulary, and the agreed rules.
2. Complete `generalise_starter.py` (copy it to
   `generalise.py`) so it computes every RESULT value
   from `generalise.json` at run time.
3. Write the generalisation memo in
   `generalisation-memo-template.md`: what the product
   absorbs and in what order, what stays custom and why,
   what retires, and what the maintenance arithmetic says.
4. Score yourself against `RUBRIC.md` (24 points) before
   reading `SOLUTION.md`.

## Files

- `generalisation-context.md` — the engagement and the
  agreed classification rules.
- `generalise.json` — the twelve candidates and the
  agreed thresholds.
- `generalise_starter.py` / `test_generalise.py` —
  starter and grader.
- `generalisation-memo-template.md` — the memo the
  product team reads.
- `RUBRIC.md`, `SOLUTION.md` — grading and the reference
  answers.
