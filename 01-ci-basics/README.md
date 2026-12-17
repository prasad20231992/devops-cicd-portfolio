# 01 – CI basics: lint and test on every push

**Workflow file:** [`.github/workflows/01-ci-basics.yml`](../.github/workflows/01-ci-basics.yml)

## What problem this solves
Without CI, a broken change can reach production because nobody ran the tests.
With CI, GitHub runs the checks automatically on every push and pull request,
and shows a green tick or a red X.

## What the app is
A tiny Flask API with an SLA checker, similar to what a support team uses:
- `GET /health` returns `{"status": "ok"}`
- `GET /sla?priority=P1&minutes=50` returns `within`, `at_risk` or `breached`

## What the pipeline does, step by step
| Step | What happens | Why |
|---|---|---|
| Trigger | Runs on push / PR that changes this folder | Saves runner minutes |
| Matrix | Runs on Python 3.10, 3.11, 3.12 in parallel | Catches version-specific bugs |
| Checkout | Downloads the repo onto a fresh Ubuntu VM | Every run starts clean |
| Setup Python + pip cache | Installs Python, reuses downloaded packages | Faster runs |
| Lint (ruff) | Checks code style and common mistakes | Cheap early failure |
| Tests (pytest) | Runs 8 test cases | Proves the logic works |

## git vs GitHub Actions
- `git commit` / `git push` = **you** save and upload code.
- GitHub Actions = **GitHub** reacts to that push and runs jobs on its own servers.

## Run it locally
```bash
cd 01-ci-basics
pip install -r requirements.txt
ruff check . && pytest -v
```

## Interview questions this prepares you for
1. What is the difference between CI and CD?
2. What is a runner? (A VM that GitHub starts to run your job.)
3. Why use a matrix build?
4. How do you stop a broken PR from merging? (Branch protection + required status checks.)
5. How do you speed up a pipeline? (Caching, path filters, parallel jobs.)
