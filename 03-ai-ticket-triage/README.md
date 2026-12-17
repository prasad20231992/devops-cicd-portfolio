# 03 – AI ticket triage with an eval gate (LLMOps)

**Workflow file:** [`.github/workflows/03-ai-triage.yml`](../.github/workflows/03-ai-triage.yml)

## What problem this solves
Support teams spend time reading every ticket to decide priority and owner team.
This service sends the ticket to Claude and gets back strict JSON:
`category`, `priority` (P1–P3), `team`, `summary`.

The DevOps part: **a prompt is code**. If someone edits the prompt and triage gets
worse, the pipeline catches it before merge – exactly like a failing unit test.

## How it works
- `triage/triage.py` – calls Claude with **structured outputs** (a JSON schema built
  from a Pydantic model), so the response is always valid JSON with allowed values.
  It handles the `refusal` stop reason and enables server-side fallback.
- `tests/` – fast offline tests using a fake client (no API cost, run on every push).
- `evals/tickets.jsonl` – 8 labelled tickets. `evals/run_eval.py` scores accuracy
  and exits with code 1 below 75%.

## Pipeline
| Job | Runs when | Cost |
|---|---|---|
| unit-tests | every push / PR | free |
| eval | after unit tests, only if the `ANTHROPIC_API_KEY` repo secret is set | a few cents |

To turn on the eval: repo **Settings → Secrets and variables → Actions → New secret**
named `ANTHROPIC_API_KEY`.

## Run locally
```bash
cd 03-ai-ticket-triage
pip install -r requirements.txt
pytest -v                                   # offline
export ANTHROPIC_API_KEY=...                # then:
python -m triage.triage "Our site is down with a 500 error"
python -m evals.run_eval
```

## Interview questions this prepares you for
1. How do you test something non-deterministic like an LLM? (Labelled eval set + threshold.)
2. Why mock the model in unit tests? (Speed, cost, no flakiness.)
3. How do you keep API keys safe in CI? (Repo secrets, never in code or logs.)
4. How do you guarantee machine-readable output from an LLM? (Structured outputs / JSON schema.)
5. What would you monitor in production? (Accuracy drift, latency, cost per ticket, refusals.)
