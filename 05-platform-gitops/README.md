# 05 – Platform project: Terraform + EKS + GitHub Actions + Argo CD (GitOps)

One small but complete delivery platform. It deploys the SLA API from project 02 onto Kubernetes on AWS.

```
 developer ──git push──► GitHub
                           │
              GitHub Actions (.github/workflows/05-platform.yml)
              ├─ terraform fmt / validate        (infra checks)
              ├─ kubeconform                      (manifest checks)
              ├─ build + Trivy scan image
              ├─ push image to ECR  (OIDC role, no stored AWS keys)
              └─ commit new image tag to k8s/overlays/dev
                           │
                     Argo CD (inside EKS) watches this repo
                           │  sees the new tag → syncs
                           ▼
                EKS cluster ─ Deployment / Service / HPA
                (VPC, EKS, ECR all created by Terraform)
```

## Why this design (talking points)
- **Infrastructure as Code (Terraform):** the whole environment can be rebuilt or reviewed from git. No clicking in the console.
- **CI does the building, GitOps does the deploying:** the pipeline never runs `kubectl apply`. Argo CD *pulls* the desired state from git, so git is the single source of truth, rollback is a `git revert`, and drift is auto-corrected.
- **No long-lived cloud keys:** GitHub Actions assumes an AWS role through OIDC (trust policy in [`../04-aws-ai-services/iam/github-oidc-trust-policy.json`](../04-aws-ai-services/iam/github-oidc-trust-policy.json)).
- **Kustomize overlays:** one base; dev and prod differ only in replica count, resources and image tag.
- **GitLab equivalent:** [`.gitlab-ci.yml`](.gitlab-ci.yml) shows the same pipeline in GitLab CI syntax, since many companies use GitLab.

## Folder map
| Path | What's inside |
|---|---|
| `terraform/` | VPC (2 AZs), EKS cluster with managed node group, ECR repo, outputs |
| `k8s/base/` | Namespace, Deployment (probes, limits, non-root), Service, HPA |
| `k8s/overlays/dev/` | Kustomize overlay: image tag and replicas for dev |
| `argocd/application.yaml` | Argo CD Application that tracks `k8s/overlays/dev` |
| `.gitlab-ci.yml` | The same CI in GitLab syntax |

## What runs for free on every push (no AWS needed)
`terraform fmt -check`, `terraform validate`, `kubeconform` on the rendered manifests, and the Docker build and Trivy scan. The AWS steps (push to ECR, update the tag) are **switched off** until you set the repo variable `AWS_DEPLOY_ENABLED=true`.

## Deploy it yourself later (about 1 hour, roughly $0.30/hour while running)
```bash
# 1. Infrastructure
cd 05-platform-gitops/terraform
terraform init
terraform apply                       # about 15 minutes; creates VPC, EKS, ECR
aws eks update-kubeconfig --name learn-eks --region us-east-1

# 2. Install Argo CD
kubectl create namespace argocd
kubectl apply -n argocd -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml
# Private repo: add a read-only deploy key or token in Argo CD (Settings → Repositories)
kubectl apply -f ../argocd/application.yaml

# 3. Turn on CI deploys: repo Settings → Variables → AWS_DEPLOY_ENABLED=true,
#    AWS_ROLE_ARN=<deploy role>, ECR_REPOSITORY=<terraform output ecr_repository_url>

# 4. Push a change → watch Actions build it → watch Argo CD sync
kubectl -n argocd port-forward svc/argocd-server 8080:443   # UI at https://localhost:8080

# 5. ALWAYS clean up
kubectl delete -f ../argocd/application.yaml
terraform destroy
```

## Interview questions
1. Push-based CD (kubectl in the pipeline) vs pull-based GitOps (Argo CD): pros and cons?
2. Where is Terraform state kept, and why does it need locking? (S3 backend with locking; shown commented out in `versions.tf`.)
3. How do you promote dev → prod? (A PR that bumps the tag in the prod overlay, plus approval.)
4. How do you roll back? (Revert the commit; Argo CD syncs back. Or `argocd app rollback`.)
5. How do you keep secrets out of git? (External Secrets Operator or Sealed Secrets, AWS Secrets Manager.)
6. What does `terraform plan` show in a PR, and why review it?
