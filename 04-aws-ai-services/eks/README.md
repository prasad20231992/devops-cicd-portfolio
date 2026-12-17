# Amazon EKS – managed Kubernetes

## What it is
AWS runs the Kubernetes **control plane** (API server, etcd) for you; your containers run on **worker nodes** (EC2 managed node groups or Fargate). You deploy with normal `kubectl` / Helm / Argo CD.

## Concepts to explain
| Concept | Plain English |
|---|---|
| Pod | One or more containers that run together |
| Deployment | Keeps N copies of a pod running, and does rolling updates |
| Service | A stable network name and address for a set of pods |
| Ingress / AWS Load Balancer Controller | Exposes the service to the internet through an ALB |
| HPA | Adds or removes pods based on CPU or other metrics |
| Namespace | A folder to separate teams or environments |
| IRSA / Pod Identity | Gives a pod its own IAM role, with no keys |
| Managed node group | EC2 workers that AWS patches and replaces for you |

## Hands-on
The full working setup (Terraform for VPC + EKS + ECR, Kubernetes manifests, CI with GitHub Actions, GitOps with Argo CD) is in **[../../05-platform-gitops](../../05-platform-gitops/)**.

Quick commands after the cluster exists:
```bash
aws eks update-kubeconfig --name learn-eks --region us-east-1
kubectl get nodes
kubectl get pods -A
kubectl -n sla-api get deploy,svc,hpa
kubectl -n sla-api logs deploy/sla-api
kubectl -n sla-api rollout undo deploy/sla-api        # roll back
```

## Cost warning
The EKS control plane costs **about $0.10 per hour (about $73 a month)** plus nodes and a NAT gateway. Practise, then `terraform destroy` the same day.

## Interview questions
1. EKS vs ECS vs Lambda: how do you choose?
2. How do you do zero-downtime deployments? (Rolling update, readiness probes, PodDisruptionBudget.)
3. How do pods get AWS permissions securely? (IRSA / Pod Identity.)
4. How do you scale? (HPA for pods, Cluster Autoscaler or Karpenter for nodes.)
5. A pod is in CrashLoopBackOff: how do you debug it? (`kubectl describe`, `logs --previous`, events, probes, limits.)
