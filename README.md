# DevOps & AI deployment portfolio (personal learning projects)

Six hands-on projects covering CI/CD, containers, AWS (Bedrock, SageMaker, EKS, Lambda, IAM), Terraform, Kubernetes, GitOps, and LLMOps/MLOps. Each folder has its own plain-English README and interview questions.

| # | Project | Shows | Workflow |
|---|---|---|---|
| 01 | [CI basics](01-ci-basics/) | Lint + test on every push, matrix builds, caching | `01-ci-basics.yml` |
| 02 | [Docker build, scan & publish](02-docker-deploy/) | Multi-stage Dockerfile, Trivy scan, smoke test, push to GHCR | `02-docker-deploy.yml` |
| 03 | [AI ticket triage + eval gate](03-ai-ticket-triage/) | Claude API with structured outputs, mocked tests, LLM eval as a merge gate | `03-ai-triage.yml` |
| 04 | [AWS AI services guide](04-aws-ai-services/) | Bedrock, SageMaker, EKS, Lambda, IAM: guides, deploy steps, sample code | (guide) |
| 05 | [Platform: Terraform + EKS + Argo CD](05-platform-gitops/) | IaC, Kubernetes, OIDC to AWS, GitOps, plus a GitLab CI version | `05-platform.yml` |
| 06 | [LLMOps & MLOps](06-llmops-mlops/) | MLflow + quality gate, drift, prompt versioning, A/B evals, guardrails, cost telemetry | `06-llmops-mlops.yml` |

**Start here:** [docs/PWC-GAP-MAP.md](docs/PWC-GAP-MAP.md) (what each project covers) and [docs/HOW-TO-EXPLAIN.md](docs/HOW-TO-EXPLAIN.md) (how to talk about it in interviews).

Domain: support operations (SLA checks, ticket triage), the kind of tooling a technical support or service delivery team runs.

## How GitHub Actions works (30-second version)
1. You `git push`.
2. GitHub reads `.github/workflows/*.yml` and finds workflows whose `on:` matches the event.
3. It starts a fresh VM (a *runner*), runs each *step*, and reports pass/fail on the commit or PR.

## Cost notes
- GitHub: private repos are free. Actions gives about 2,000 free minutes a month on private repos; these workflows use a few minutes per push.
- AWS: nothing here runs on AWS until you deploy it yourself. Each guide lists costs and cleanup commands.
