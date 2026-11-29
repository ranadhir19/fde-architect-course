# FDE 3.08 — The Rescue Engagement

Phase 3 (Deploy & Land), Layer 8. You did not build this
system. A previous vendor did, the sponsor who bought it has
left, the users route around it, and leadership wants to know
whether to repair it, rebuild it, or retire it. This exercise
runs the audit the way a rescue is actually run: audit before
you touch, separate what is broken from what is merely
unloved, measure the core on a fresh eval nobody curated for
you, and make the call under rules agreed before the audit
started.

## The exercise

Calloway Manufacturing (fictional) inherited a supplier-manual
search assistant from a vendor engagement that ended badly.
`audit.json` holds the audit's raw record: the fourteen areas
examined and their dispositions, the complaint log's triage,
the fresh-eval measurement of the core, and the costed repair
and rebuild options. The decision rules were agreed with the
customer **before the audit started, in writing** — your job
is to apply them exactly as written, then write the audit
memo that carries the call. This is the audit memo Capstone 4
asks for, in miniature.

1. Read `rescue-context.md` — the inheritance, the disposition
   vocabulary, the triage rule, and the decision rules, agreed
   before the audit.
2. Complete `audit_starter.py` (copy it to `audit.py`) so it
   computes every RESULT value from `audit.json` at run time.
3. Write the audit memo in `audit-memo-template.md`: what is
   broken, what is merely unloved, what is sound, the core
   measurement, the costed options, and the call — told
   truthfully without burying the predecessor.
4. Score yourself against `RUBRIC.md` (24 points) before
   reading `SOLUTION.md`.

## Files

- `rescue-context.md` — the engagement, the agreed audit and
  decision rules, the verdict vocabulary.
- `audit.json` — the fourteen audited areas, the complaint
  triage, the fresh eval, and the costed options.
- `audit_starter.py` / `test_audit.py` — starter and grader.
- `audit-memo-template.md` — the memo leadership reads.
- `RUBRIC.md`, `SOLUTION.md` — grading and the reference
  answers.
