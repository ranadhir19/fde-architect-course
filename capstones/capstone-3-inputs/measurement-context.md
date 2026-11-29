# Kestrel Freight Lines — Measurement context (agreed before the canary)

These rules were agreed with the CFO's office **before** the
assistant went live at Harbourview. They are the rules of the
engagement. If your analysis needs a different rule, say so
explicitly in your deliverable and show both numbers — never
silently swap the rule.

## Rates

- Loaded processor cost: **46 dollars per hour**.
- Rework cost: **24 dollars per reworked document** (re-entry,
  correction, and the customer-service contact it generates).
- The assistant's costs are the vendor ledger, all-in:
  platform, per-document fees, the build cost amortised over
  36 months, and the support allocation. No other cost lines
  exist; if you believe one is missing, name it as an
  assumption, do not invent a figure.

## Measurement rules

1. **The comparator of record is the concurrent control**,
   never the pre-deployment baseline alone. The baseline is
   context: it tells you where the operation started, not
   what would have happened without the assistant.
2. **Count only measured deltas**: handling time and avoided
   rework. No credit for "better morale", "fewer complaints",
   or any benefit nobody measured.
3. **Report per document type as well as blended.** A blended
   win that is a loss on one document type gets reported as
   exactly that.
4. **A segment that lost money is reported as losing money**
   and carved out of the recommendation — never averaged
   away inside a positive total.
5. **State your uncertainty.** Three months, one depot: say
   what the number would need to survive (a fourth month, a
   second depot, a volume drop) before the CFO should treat
   it as settled.
6. **The staffing change is a fact, not an excuse.** Handle
   it in the design (rule 1 exists because of it); do not
   use it to argue the control number up or down by hand.

## The question

The CFO's question is the whole engagement: *did it pay?*
Your one-pager answers that question, with the number, the
comparator, the carve-outs, and the recommendation that
follows — including the recommendation that follows from a
negative number, if that is the number you get.
