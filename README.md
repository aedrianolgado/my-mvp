# RuriBot: agri loan gap list (MVP)

Upload a farmer's loan documents and get **one list of everything missing or wrong**, cited to the bank's
checklist, so the borrower only has to come back **once**.

**Live demo:** https://my-mvp-liard.vercel.app — click **Use the synthetic sample set**.

> **Team project.** Sandro ([`alessandrocruz5`](https://github.com/alessandrocruz5)) built the RuriBot foundation
> in [`amihan-inclusive-payments`](https://github.com/alessandrocruz5/amihan-inclusive-payments)
> (`ruri-bot/prototype`). This repo is the team's deployed copy, with the Vercel setup, a Google Stitch front end,
> project rules and evals. It is presented from one computer but belongs to the whole team.

## The problem
Rural-bank loan officers build each agri-loan file by hand. Missing or wrong documents send the farmer back for
another trip, often more than once, and each small loan ends up costing more staff time than it earns. Thin-file
farmers wait, get declined, or stay with informal lenders. Details: [`ruribot/PROBLEM.md`](ruribot/PROBLEM.md).

## What RuriBot does
1. The officer enters the applicant's name and uploads photos or scans of their documents.
2. A model **only reads** each document: type, legibility, name, issue and expiry dates.
3. **Plain code** checks those facts against the checklist in `ruribot/policy.yaml` (6 requirements).
4. The officer gets a table (present / problem / missing, each with its clause) and a ready-to-send message
   listing everything the borrower must bring in **one** visit.

RuriBot makes **no approve/decline decision**. The loan officer decides.

| Metric | Why |
|---|---|
| **Borrower return trips per loan file** (primary) | The whole point: one visit after the gap list |
| Officer hours per file | Less rework and re-checking |
| Evals passed: 10/10 (release bar ≥ 9/10 + must-pass) | Quality gate before every release ([`evals.md`](evals.md)) |

## Run it locally
```bash
cd ruribot
python -m venv .venv
.venv/bin/pip install -r requirements.txt          # Windows: .venv\Scripts\pip ...
DEMO_OFFLINE=1 .venv/bin/uvicorn app:app --port 8000
```
Open http://127.0.0.1:8000. Run the evals with `.venv/bin/python evals/run_evals.py`.

- **Offline demo** (`DEMO_OFFLINE=1`): synthetic sample set only, no model, free. This is what the live site runs.
- **Live mode:** set `ANTHROPIC_API_KEY` (in Vercel: project Settings → Environment Variables, Production only,
  then redeploy). Use synthetic documents only until real borrower data is cleared by compliance.
- Sample dates are relative to the last `generate_samples.py` run. Re-run it every few months.

## How it was built (tools and MCPs)
| Tool / MCP | Used for |
|---|---|
| Claude Code (cloud session) | Cloning, copying the prototype, Vercel config, docs, evals, deployment |
| **Vercel MCP** | Creating and configuring the project, environment variables, deploying, build logs, runtime errors |
| **Google Stitch MCP** | Designing the screens and building the front end from them (Claude Code on the presenter's computer) |
| **Google Docs / Drive** | Summary document of the project |
| Gmail | Draft email to share the project (draft only, not sent) |
| GitHub (via Claude Code) | Repos `my-mvp` and `AmihanFDE`, pushes to the `ruribot-vercel` branch |

## Repo map
| Path | What |
|---|---|
| `ruribot/` | The app (FastAPI), checklist, front end, samples, evals, Vercel config |
| `ruribot/PROBLEM.md` | Problem statement, scope, users, constraints, open questions |
| `ruribot/chat.md` | Design-session transcript from building the prototype |
| `CLAUDE.md` | Project rules for Claude (panel feedback applied to RuriBot) |
| `evals.md` | The 10 eval cases and how to score them |

## Where this came from
We started with a **Rural Bank KYC Copilot** covering five onboarding problems (unclear counter rules,
unverifiable documents, customers turned away, compliance bottleneck, thin-file accounts). Following the panel's
advice to question the prototype and count the cost, we moved to the loan-file bottleneck: identity is no longer
the main barrier, the back office is. The KYC rules, evals and fictional test data are archived in the
[`AmihanFDE`](https://github.com/aedrianolgado/AmihanFDE) repo under `archive/kyc-copilot/`.

## Not in the MVP yet
Cash-flow estimate from wallet statements, cross-document checks, bank LOS data, audit-trail storage, login,
borrower messaging, resumable uploads, Filipino-language output. All synthetic data; clause IDs are placeholders.
