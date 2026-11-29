# Worked Example — FDE 3.05: The Postmortem That Kept the Customer

Bramble & Cole (fictional), a regional accounting firm, lost its
document classifier for ninety minutes during filing week — no PHI,
no leak, just down, in front of forty accountants. The deployment
survived. The postmortem is why.

Three annotations from that incident:

1. **The timeline nobody argued with.** The FDE's postmortem carried
   eleven timestamps, each traceable to a log line, including the
   nineteen minutes before anyone paged her — recorded as the
   incident's first finding, against her own team. A customer can
   forgive a gap it can see. What it cannot forgive is discovering
   the gap later, in a version of the story that had been tidied.
2. **The restore that waited.** The fix was ready forty minutes
   before the service came back. The extra forty were evidence
   preservation and a staged restart with the customer's IT lead
   watching — agreed on the call, in that order, out loud. The
   postmortem names the wait and its reason, so the delay reads as
   discipline rather than drift.
3. **The corrective action with a class, not an instance.** "Restart
   the worker" would have closed the ticket. The postmortem instead
   committed to health checks on every worker in the deployment and
   an alert on the queue depth that had announced this failure
   nineteen minutes before the page — a fix for the class of silent
   stalls, dated and owned.

The lesson the exercise grades: an incident at a customer site is
two deliverables — the recovery, and an account of it the customer
can verify. The second is the one that decides whether there is a
next engagement.
