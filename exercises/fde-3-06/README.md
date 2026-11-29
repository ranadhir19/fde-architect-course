# FDE 3.06 — Adoption Is the Deliverable

Phase 3 (Deploy & Land), Layer 7. The system passed its rollout
gates and is live for everyone it was built for. That is not the
deliverable. The deliverable is people actually changing how they
work — and the numbers in this exercise say they mostly have not.

## The exercise

Meridian Parts (fictional), a wholesale parts distributor, rolled
out a stock-and-orders assistant six weeks ago to three cohorts:
Dispatch, Billing, and Field Operations. `adoption.json` holds the
week-1 and week-6 usage counts, the week-6 task split between the
new system and the old way, and the champion coverage. The adoption
targets were agreed with the customer **before rollout, in writing**
— your job is to apply them exactly as written, then write the plan
that fixes what they expose.

1. Read `adoption-context.md` — the targets, the leading-indicator
   definitions, and the verdict vocabulary, agreed before rollout.
2. Complete `adoption_starter.py` (copy it to `adoption.py`) so it
   computes every RESULT value from `adoption.json` at run time.
3. Write the adoption plan in `adoption-plan-template.md`: which
   cohort you intervene in first and why, the workflow change (not
   another training announcement), the champion gap closed by name
   of role, and the leading indicator you will watch weekly.
4. Score yourself against `RUBRIC.md` (24 points) before reading
   `SOLUTION.md`.

## Files

- `adoption-context.md` — the engagement, the agreed targets, the
  indicator definitions.
- `adoption.json` — 3 cohorts with eligible, week-1 and week-6
  active users, week-6 system and total tasks, and champion counts.
- `adoption_starter.py` / `test_adoption.py` — starter and grader.
- `adoption-plan-template.md` — the plan you send the customer.
- `RUBRIC.md`, `SOLUTION.md` — grading and the reference answers.
