# How to talk about these projects with employers

## The honest framing (use this sentence)
> "Alongside my role leading L2 technical support at Genpact, I've been building hands-on projects to deepen my DevOps and AI-deployment skills: CI/CD with GitHub Actions, Terraform and Kubernetes on AWS with Argo CD, and LLMOps with Claude on Bedrock. I can walk you through the design and the trade-offs."

- Call them **personal / hands-on projects**. Do not present them as production work at your employer.
- Put them on the resume under **Projects** with a link (share access to this private repo with the interviewer, or make a public copy).
- Your strength is the **combination**: years of running hosting and support operations (SLAs, incidents, escalations, customers) **plus** knowing how the delivery pipeline works.

## A 2-minute walkthrough (practise it out loud)
1. **Problem:** "Support teams triage tickets by hand and deployments were manual, so I built a small platform to automate both."
2. **CI (01, 02):** "Every push is linted, tested, built into a container, scanned with Trivy and smoke-tested, and only main gets published."
3. **Platform (05):** "Terraform creates the VPC, EKS and ECR. CI builds the image and commits the new tag; Argo CD pulls it into the cluster. Rollback is a git revert. No AWS keys are stored: GitHub uses OIDC."
4. **AI (03, 06):** "Claude triages tickets with schema-enforced JSON. Prompts are versioned in git, and a labelled eval set gates every change in CI, like unit tests. PII is masked before the call, and every call logs latency, tokens and cost."
5. **Trade-offs:** "One NAT gateway to save cost (not highly available), serverless SageMaker endpoint to scale to zero, low effort on simple classification to keep latency and cost down."

## STAR answer linking your real job to this
- **S:** P1 hosting outages need fast, correct routing to L2 teams.
- **T:** Reduce misrouted tickets and time to the right team.
- **A:** (Real work) defined priority rules and escalation paths; (project) encoded them into an AI triage service with an eval set built from those rules.
- **R:** Be honest: the project shows the approach; quote real numbers only from your real job.

## Questions to expect, and where your answer lives
| Question | See |
|---|---|
| How do you deploy safely to Kubernetes? | 05 README, rolling update, probes, Argo CD |
| How do you secure CI/CD to AWS? | 04/iam, OIDC trust policy |
| How do you test an LLM feature? | 03 and 06 READMEs |
| Bedrock or SageMaker? | 04/bedrock README |
| What would you monitor? | 06 telemetry and drift |
