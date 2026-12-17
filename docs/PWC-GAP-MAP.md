# Requirement → project map (PwC Manager, Forward Deployment Engineer – DevOps / AI Deployment)

Use this to prepare: for each requirement, know which project shows it and what to say.

| Requirement in the job post | Where it is in this repo | Status for me |
|---|---|---|
| AWS Bedrock | 04/bedrock, 04/lambda | Learnt: code + guide; deploy later |
| AWS SageMaker | 04/sagemaker, 06/mlops | Learnt: code + guide; deploy later |
| AWS EKS | 04/eks, 05 (Terraform EKS) | Learnt: IaC written; deploy later |
| AWS Lambda | 04/lambda | Learnt: code + guide |
| IAM / security | 04/iam (least privilege, OIDC trust), 05 (OIDC deploy role, non-root pods) | Learnt |
| Kubernetes | 05/k8s (Deployment, Service, HPA, probes, Kustomize) | Learnt |
| Terraform | 05/terraform (VPC, EKS, ECR, remote-state notes) | Learnt |
| CI/CD – GitHub Actions | 01, 02, 03, 05, 06 workflows | Runs on every push |
| CI/CD – GitLab CI | 05/.gitlab-ci.yml | Reference pipeline |
| CI/CD – Argo CD / GitOps | 05/argocd | Learnt; deploy later |
| LLMOps | 03 (eval gate), 06/llmops (prompt versions, A/B eval, guardrails, telemetry) | Runs in CI |
| MLOps | 06/mlops (MLflow tracking, quality gate, registry, drift) | Runs in CI |
| Containers / security scanning | 02 (multi-stage, Trivy, non-root, healthcheck) | Runs in CI |
| Leading teams / client relationships | My real experience: Technical Support Manager at Genpact | Real experience |

## Still to do yourself
- [ ] Deploy 04/bedrock and 04/lambda in your AWS account (a few cents)
- [ ] Run 05 end to end once: `terraform apply` → Argo CD sync → `terraform destroy` (about $1 for an afternoon)
- [ ] Add an `ANTHROPIC_API_KEY` secret and watch the 03 and 06 evals run
- [ ] Take screenshots of each successful run, for interviews
