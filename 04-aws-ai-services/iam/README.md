# IAM – Identity and Access Management

## What it is
IAM decides **who** (a user, a role, a service) can do **what** (actions such as `bedrock:InvokeModel`) on **which** resources (ARNs). Everything in AWS is denied unless a policy allows it.

## Key ideas to say in an interview
| Term | Meaning |
|---|---|
| User | A person or app with long-lived credentials. Avoid them for apps. |
| Role | An identity that is *assumed* and hands out temporary credentials. Use these for Lambda, EKS pods and CI pipelines. |
| Policy | A JSON document listing allowed or denied actions. |
| Least privilege | Grant only the actions and resources needed, nothing more. |
| Trust policy | Says *who may assume* a role, for example `lambda.amazonaws.com`. |
| OIDC federation | Lets GitHub Actions or EKS pods assume a role **with no stored keys**. |
| IRSA / EKS Pod Identity | Gives one Kubernetes service account its own IAM role. |

## Files here
- [`bedrock-invoke-policy.json`](bedrock-invoke-policy.json): allows invoking only Claude models in one region.
- [`lambda-trust-policy.json`](lambda-trust-policy.json): lets Lambda assume the role.
- [`github-oidc-trust-policy.json`](github-oidc-trust-policy.json): lets **only your repo's main branch** assume a deploy role.

## Try it
```bash
aws iam create-role --role-name triage-lambda-role \
  --assume-role-policy-document file://lambda-trust-policy.json
aws iam put-role-policy --role-name triage-lambda-role \
  --policy-name bedrock-invoke --policy-document file://bedrock-invoke-policy.json
aws iam attach-role-policy --role-name triage-lambda-role \
  --policy-arn arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole
```
Cost: IAM is free.

## Interview questions
1. Role vs user: why should apps use roles?
2. How does GitHub Actions deploy to AWS without storing access keys? (OIDC + `sts:AssumeRoleWithWebIdentity`.)
3. How would you limit a role to one model, or one S3 prefix? (Resource ARNs and conditions.)
4. What is an explicit deny, and how does it beat an allow?
5. How do you audit who did what? (CloudTrail.)
