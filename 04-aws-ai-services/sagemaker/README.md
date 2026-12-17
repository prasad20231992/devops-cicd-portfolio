# Amazon SageMaker – train and host your own ML models

## What it is
SageMaker is a set of managed tools for the whole ML lifecycle: notebooks (Studio), training jobs, a **model registry**, **real-time endpoints**, batch transform, **Pipelines** (ML CI/CD) and **Model Monitor** (drift detection).

## Lifecycle, and the service piece for each stage
| Stage | SageMaker piece |
|---|---|
| Explore data | Studio notebooks |
| Train | Training job (pay only while it runs) |
| Track experiments | SageMaker Experiments, or managed MLflow |
| Approve a model | Model Registry (approval status: Pending → Approved) |
| Deploy | Real-time endpoint, serverless endpoint, or batch transform |
| Watch in production | Model Monitor (data and quality drift), CloudWatch |
| Automate all of the above | SageMaker Pipelines |

## This example
[`train_and_deploy.py`](train_and_deploy.py) trains a scikit-learn model that predicts whether a ticket will breach its SLA, using the SageMaker Python SDK, and deploys it to a **serverless endpoint**, which scales to zero, so it's cheapest for learning. The training script is [`train.py`](train.py).

```bash
pip install sagemaker scikit-learn pandas
python train_and_deploy.py --role arn:aws:iam::<ACCOUNT_ID>:role/SageMakerExecutionRole
```

## Cost and cleanup
- Training: a few cents (`ml.m5.large` for about 2 minutes).
- **Real-time endpoints bill every hour they exist.** This example uses serverless; still delete it afterwards:
  `predictor.delete_endpoint()` or `aws sagemaker delete-endpoint --endpoint-name <name>`.

## Interview questions
1. Real-time vs serverless vs batch inference: when do you use each?
2. What does a model registry give you? (Versioning, approvals, lineage, rollback.)
3. What is data drift, and how do you detect it? (Model Monitor baselines.)
4. How would you do CI/CD for a model? (SageMaker Pipelines or GitHub Actions: train → evaluate → register → approve → deploy.)
