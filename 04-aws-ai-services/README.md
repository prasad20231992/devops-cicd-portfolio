# 04 – AWS AI & platform services: a hands-on guide

The PwC role asks for AWS **Bedrock, SageMaker, EKS, Lambda and IAM**. Each folder here has:
1. **What it is**, in one paragraph
2. **When to use it** (and when not to)
3. **Deploy it yourself**, step by step with AWS CLI commands
4. **Sample code** you can run when you're ready
5. **Cost warning** and **cleanup** commands
6. **Interview questions**

| Folder | Service | One-line summary |
|---|---|---|
| [iam/](iam/) | IAM | Who can do what. **Read this first**: every other service depends on it. |
| [bedrock/](bedrock/) | Bedrock | Call foundation models (Claude and others) through an AWS API, no servers. |
| [lambda/](lambda/) | Lambda | Run a function on demand, pay per call. Here it wraps Bedrock as an API. |
| [sagemaker/](sagemaker/) | SageMaker | Train, host and monitor your *own* ML models. |
| [eks/](eks/) | EKS | Managed Kubernetes on AWS. The full build is in [05-platform-gitops](../05-platform-gitops/). |

## Suggested learning order (about 2 weekends)
IAM → Bedrock (console playground, then code) → Lambda + Bedrock → SageMaker → EKS.

## Before you deploy anything
- Create an AWS account and turn on **MFA** for the root user. Then stop using root.
- Set a **billing alarm** (Billing → Budgets → a monthly budget of $10 with an email alert).
- Install the AWS CLI and run `aws configure` with an IAM user or SSO profile, **not** root keys.
- Use one region throughout, for example `us-east-1` (most Bedrock models are there).

## How these fit together (a typical "AI deployment" on AWS)
```
User → API Gateway → Lambda ──► Bedrock (LLM)          ← IAM role grants only InvokeModel
                         └──► SageMaker endpoint (custom ML model)
Bigger workloads → containers on EKS (deployed with Terraform + Argo CD, see project 05)
```
