# 06 – MLOps and LLMOps: taking AI to production

The PwC role asks for **LLMOps / MLOps** experience. This project shows both lifecycles side by side, in small runnable pieces.

## MLOps (your own trained model)
```
data ─► train (MLflow logs params + metrics) ─► evaluate vs quality gate ─► register model
     ─► promote "candidate" → "production" alias ─► deploy (SageMaker endpoint) ─► monitor drift ─► retrain
```
| File | What it shows |
|---|---|
| [`mlops/train.py`](mlops/train.py) | Trains the SLA-breach model, logs to **MLflow**, fails if accuracy < threshold, registers the model |
| [`mlops/drift.py`](mlops/drift.py) | Population Stability Index (PSI): a simple drift check you can run on a schedule |
| `.github/workflows/06-llmops-mlops.yml` | CI: tests, then a training run with a **quality gate**, with the model saved as a build artifact |

## LLMOps (a foundation model you don't train)
```
prompt in git (versioned) ─► offline eval on a labelled set ─► gate in CI ─► deploy (Lambda / Bedrock)
     ─► guardrails at runtime ─► log tokens, latency, cost, refusals ─► review failures ─► new prompt version
```
| File | What it shows |
|---|---|
| [`llmops/prompts/triage_v1.yaml`](llmops/prompts/triage_v1.yaml), `triage_v2.yaml` | **Prompts as versioned config**, not hard-coded strings |
| [`llmops/registry.py`](llmops/registry.py) | Loads a prompt by version, so you can roll back with one config change |
| [`llmops/guardrails.py`](llmops/guardrails.py) | Masks PII (emails, phone numbers, card numbers) before text goes to the model, and checks output |
| [`llmops/telemetry.py`](llmops/telemetry.py) | Logs latency, tokens and **cost per call** as JSON (ready for CloudWatch or Datadog) |
| [`llmops/evals/compare_prompts.py`](llmops/evals/compare_prompts.py) | Runs v1 and v2 on the same labelled set and reports which wins: an A/B test before rollout |

## MLOps vs LLMOps: what changes
| | MLOps | LLMOps |
|---|---|---|
| What you version | Data, code, model weights | Prompts, model ID, retrieval config |
| Main quality check | Accuracy / F1 on a test set | Eval set plus LLM- or human-graded rubric |
| Main risks | Data drift, stale model | Hallucination, prompt injection, PII leakage, cost spikes |
| Deploy unit | Model artifact on an endpoint | Prompt version + model ID + guardrail config |
| AWS services | SageMaker (Pipelines, Registry, Monitor) | Bedrock (Guardrails, Evaluations, Knowledge Bases) |

## Run it (in the cloud)
Everything runs in GitHub Actions on push. No local setup is needed. The live Claude eval (`compare_prompts.py`) only runs if you add an `ANTHROPIC_API_KEY` repo secret.

Locally, if you want later:
```bash
cd 06-llmops-mlops
pip install -r requirements.txt
pytest -v
python -m mlops.train            # then: mlflow ui --backend-store-uri sqlite:///mlflow.db  → http://localhost:5000
```

## Interview questions
1. How do you know a new prompt is better than the old one? (Offline eval set, A/B, guarded rollout.)
2. How do you roll back a bad model or prompt? (Registry alias or prompt version pointer.)
3. What do you monitor for an LLM app? (Latency p95, tokens, cost per request, refusal rate, eval score, user feedback.)
4. How do you stop PII leaking to a model provider? (Redact before sending, Bedrock Guardrails, data residency.)
5. What is drift, and what triggers retraining? (PSI or KS tests over thresholds, accuracy decay.)
6. What is prompt injection, and how do you defend against it? (Separate system and user content, least-privilege tools, output checks.)
