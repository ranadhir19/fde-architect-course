# Worked Example — FDE 3.04: The Canary That Earned Its Rollback

Larkspur Freight (fictional) rolled out a tariff-quote assistant to
one depot first. The thresholds were written on one page and signed
before the canary opened: a daily error delta above 2 points kills,
an override rate above 30 percent holds.

Three annotations from that rollout:

1. **The week that averaged out fine.** Across the first week the
   mean delta was 0.8 — comfortable. Day four alone was 2.4. The
   average was the argument for doing nothing; the daily rule was
   the argument the team had agreed to obey while they were still
   calm. They obeyed the rule. The postmortem found a tariff table
   that updated on day four and broke one lane's quotes — a fault
   the average would have hidden for weeks.
2. **The hold that was good news.** An override spike to 36
   percent on day two looked like rejection. Shadowing showed
   dispatchers overriding because the assistant quoted a lane they
   knew was closed for roadworks — the model was right about the
   tariff and wrong about the world. The hold bought the day that
   found it; a kill would have thrown away a working system.
3. **The gate named before the counts.** Every argument in the
   week-three review had already been settled by the one signed
   page: what counts, per day, and who decides. The review took
   twenty minutes because nobody was negotiating the ruler while
   holding the measurement.

The lesson the exercise grades: rollout engineering is the
discipline of deciding in advance — thresholds, owners, and the
vocabulary of the verdict — so that the day the numbers turn, the
decision is already made.
