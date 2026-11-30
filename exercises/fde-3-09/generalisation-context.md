# Generalisation context — Cedarbrook Home Goods (fictional)

Cedarbrook is a home-goods retailer whose support triage
deployment (the Capstone 1 customer, six months on) now
runs in production. The engagement team built twelve
capabilities along the way: some were always meant to be
product features, some exist only because Cedarbrook's
returns policy, rota, and spreadsheets are Cedarbrook's,
and two are bridges that were worth building once and are
not worth maintaining forever. The product team has asked
the question every successful engagement eventually
faces: what do we absorb, what stays custom, and what do
we retire? All names and counts in this exercise are
fictional composites created for teaching.

## Classification rules — agreed before the review

- **absorb** when a candidate is used by at least the
  agreed minimum number of customers, does not depend on
  customer-specific data or rules, and passes its eval at
  or above the agreed minimum. All three conditions: a
  popular capability with a failing eval is a product
  liability, not a product feature, and a capability
  welded to one customer's data cannot ship to another
  customer at all.
- **retire** when a candidate serves at most the agreed
  maximum number of customers and its annual maintenance
  meets or exceeds the agreed heavy-maintenance line.
  Low reach plus heavy upkeep is a bridge that has
  stopped paying for itself.
- **keep_custom** otherwise: the capability earns its
  place for this customer — a customer-specific rule pack
  with a strong eval, a low-reach tool that is cheap to
  keep — but the record does not carry it into the
  product, and the memo says why in each case.

## Rules of the exercise

- Every number in your memo comes from
  `generalise.json`, computed, not quoted from this page.
- Percentages are rounded to one decimal place, hours to
  whole hours.
- Classify by the rules, never by authorship. The
  capability its builder loves most gets the same three
  tests as every other line — a generalisation review
  that promotes by sentiment ships the team's hobbies
  and retires its evidence.
- Absorption is sequenced, not just listed: the memo
  orders the absorb lines by customers covered, so the
  product team builds the widest-reaching capability
  first.
- Retire is a deliverable, not a deletion: each retire
  line names what replaces it for the customer still
  using it, or states plainly that nothing needs to.
