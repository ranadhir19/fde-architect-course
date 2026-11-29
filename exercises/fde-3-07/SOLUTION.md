# FDE 3.07 — Reference Solution

Computed by the reference `value.py` from `value.json`;
every value below reproduces exactly.

## RESULT values

- canary_items: 12000
- control_items: 12000
- sample_ok: True
- minutes_saved_per_item: 3.5
- total_minutes_saved: 42000.0
- hours_saved: 700.0
- time_value_usd: 33600
- errors_avoided: 192
- rework_value_usd: 4992
- gross_benefit_usd: 38592
- total_cost_usd: 24000
- net_benefit_usd: 14592
- roi_pct: 60.8
- benefit_cost_ratio: 1.61
- segment_gross_usd: Standard invoices 33714,
  Cross-border 6920, Hazmat exceptions -2042
- negative_segments: Hazmat exceptions
- segments_negative: 1
- verdict: proven_with_carveout

## Reading the counts

- The headline is real, and it is narrower than it looks.
  Against the concurrent control — not the baseline — the
  canary saved 3.5 minutes per item on 12,000 items: 700
  hours, 33,600 dollars of handling time, plus 192 avoided
  errors worth 4,992 dollars of rework. Gross 38,592
  against all-in costs of 24,000 leaves a net of 14,592,
  an ROI of 60.8 percent for the eight-week period.
- The baseline would have flattered the proof. Baseline
  minutes per item were 14.8 against the control's 14.5:
  comparing the canary to the baseline instead of the
  control would have invented 0.3 minutes per item —
  2,880 dollars of value that belongs to the season, not
  the system. The control group is what makes the number
  safe to say out loud.
- One segment lost money, on both measures at once.
  Hazmat exceptions ran slower with the assistant than
  without it (18.5 against 16.5 minutes) and errored more
  (6.4 against 4.7 percent): a gross of −2,042 dollars on
  1,000 items. The other two segments more than cover it —
  and covering it is not the same as it not existing.
- The hazmat pattern has a plausible mechanism, stated as
  a hypothesis, not a finding: hazmat paperwork is checked
  against a regulation text the draft summarises, and a
  summarised check invites a faster, shallower approval.
  The exercise grades the carve-out, not the explanation.

## The call

Proven with carve-out, in the agreed vocabulary: extend
the assistant to the full standard-invoice and cross-border
volume next period, carve hazmat exceptions out of the
rollout and back to the manual process, and re-measure
hazmat only if a redesigned check — full regulation text,
no summary — is built and run as its own canary. The
one-pager reports the −2,042 on its own line, because the
next proof's credibility is bought with this one's honesty.
