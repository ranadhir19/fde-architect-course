# FDE 3.09 Rubric — 24 points

## Computed accuracy (14 points, via test_generalise.py)

- 2 points per passing grader test, 7 tests: review
  scope and classifications, absorbed layers, the absorb
  list, the retire list, maintenance arithmetic, reach,
  and the absorbed set's eval mean.

## The generalisation memo (10 points)

- All three classes reported with their computed
  counts — absorb, keep_custom, and retire each get
  their lines, not only the absorb list (3).
- Each keep_custom line carries its named reason from
  the record (customer-specific, below the reach line,
  or below the eval line), not a general apology for
  staying custom (3).
- The absorb lines sequenced by customers covered, and
  the maintenance arithmetic stated for all three
  classes (2).
- Each retire line names what replaces it for the
  customer still using it, or states plainly that
  nothing needs to (2).

## Automatic deductions

- Absorbing a customer-specific capability: −4. A
  capability welded to one customer's rules cannot ship
  to the next customer; absorbing it exports the weld.
- Absorbing a capability below the eval minimum: −4.
  Reach does not launder a failing eval — the product
  would inherit the failure at every customer at once.
- Retiring a cheap, working custom capability because
  it is not product-shaped: −3. keep_custom exists
  precisely for lines that earn their place locally;
  retiring them to tidy the list costs the customer a
  working tool and buys the product nothing.
- Listing the absorb set without sequence: −3. An
  unordered absorb list hands the product team a pile,
  not a plan; the widest reach is built first.
