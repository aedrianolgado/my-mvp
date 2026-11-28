# Rural Bank KYC Copilot (MVP)

AI-assisted onboarding and KYC (Know Your Customer) tools for Philippine rural banks.

> **Status:** design stage. We haven't yet decided which problem the MVP builds first, or whether we build it ourselves or design it for a bank's own team to build (see the issues).

## The problem

Rural banks want to open accounts for farmers, informal workers and young people. These customers often only have documents that can't be checked against any database. On top of that, the rules for what a teller may accept are hard to apply at the counter. The result is that **qualified customers are turned away**, and in rural areas "come back another day" usually means the bank never sees them again.

We found five connected problems:

| # | Problem | Who it hurts |
|---|---------|--------------|
| 1 | **Unclear rules at the counter.** Tellers can't hold every KYC rule in their heads, so they default to asking for more documents. | Tellers and new-accounts staff; farmers, informal workers, youth |
| 2 | **Documents that can't be verified.** Barangay certificates, cedulas and school IDs have no central database. | Tellers deciding on sight; compliance officers who inherit the doubt |
| 3 | **Qualified customers turned away.** Rural travel costs make "come back later" a lost customer. | Thin-file rural customers; the bank's growth and inclusion targets |
| 4 | **Compliance escalation bottleneck.** Unclear cases arrive as unstructured requests, so reviewers redo the teller's work. | Compliance officers, waiting tellers, customers waiting days |
| 5 | **Thin-file accounts can't move up a tier.** Light onboarding is only acceptable if the bank can see risk afterwards. | Compliance officers; customers stuck in the lowest tier |

## The solution

One idea for each problem. Each one has a single number that tells us whether it works.

| # | Proposed solution | Likely approach | Success metric |
|---|-------------------|-----------------|----------------|
| 1 | **Policy copilot.** The teller enters what the customer has. The copilot answers *accept*, *need X* or *escalate*, and cites the rule from the bank's CDD manual or BSP circulars. | Rules engine for eligibility; LLM only to explain the answer in plain language | % of cases the teller resolves correctly without leaving the counter |
| 2 | **Document plausibility check.** Phone capture with OCR, tamper checks, a face match to a live selfie, and field cross-checks, giving a plausibility score with reasons. | OCR, tamper-detection and face-match models; no LLM in the scoring | Fewer escalations caused only by an uncheckable document, tested on known-bad documents |
| 3 | **Pre-visit readiness check.** A short chat over SMS or Messenger in the customer's language that tells them exactly what to bring and books a slot (or offers a lighter account tier). | Scripted flow plus LLM for local-language replies | % of qualified applicants who open an account in one visit |
| 4 | **Escalation case packet.** Builds the packet compliance needs automatically (documents, flags, rule at issue, similar past cases) and fast-tracks low-risk cases. | LLM to assemble the packet; rules for risk triage | Median time from escalation to decision |
| 5 | **Thin-file monitoring.** Watches low-tier accounts, flags unusual activity, and suggests tier upgrades as history builds. | Rules and classical ML for anomaly detection | Precision of anomaly flags; % of accounts upgraded after review |

## Principles

These come from the panel feedback on our first presentation:

- **Use an LLM only when you have to.** If rules or classical ML can do the job, use them: they're cheaper, easier to audit and easier to defend to a regulator.
- **Regulation comes first.** The system recommends and a human decides. Every recommendation cites a rule, and when it's unsure, it escalates.
- **One number per feature.** Every feature has to move a metric we can measure.
- **Count the cost to serve.** Estimate the per-case cost (LLM, OCR, face match, SMS, review time) before building, and run a feasibility study where the cost is unclear.
- **Question the prototype.** eKYC is hard to implement. Check whether another problem should be fixed first.

## Related

Project rules (`CLAUDE.md`), fictional test data and 10 eval cases (`evals.md`) are in the [AmihanFDE](https://github.com/aedrianolgado/AmihanFDE) repository. All test data there is fictional, including the sample CDD manual.

## Deployed prototype: RuriBot (`ruribot/`)

`ruribot/` holds the RuriBot agri-loan gap-list prototype, copied from
[alessandrocruz5/amihan-inclusive-payments](https://github.com/alessandrocruz5/amihan-inclusive-payments)
(`ruri-bot/prototype` at commit `f007dbd`), together with the problem
write-up and requirements (`ruribot/PROBLEM.md`) and the design-session transcript (`ruribot/chat.md`). It is deployed on Vercel as a FastAPI app with **Root Directory** `ruribot`.

- Runs with `DEMO_OFFLINE=1` (synthetic sample set only, no model calls, no API key).
- For live mode, add `ANTHROPIC_API_KEY` in the Vercel project settings and redeploy.
- Sample dates are relative to when `generate_samples.py` was last run. Re-run it every few months
  (`cd ruribot && python generate_samples.py`) so the "recent" barangay clearance stays within 6 months.
