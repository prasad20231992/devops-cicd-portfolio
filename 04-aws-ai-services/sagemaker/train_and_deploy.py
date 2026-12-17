"""Launch a SageMaker training job, then deploy to a serverless endpoint."""
import argparse
import os

import sagemaker
from sagemaker.serverless import ServerlessInferenceConfig
from sagemaker.sklearn.estimator import SKLearn

from train import synthetic_data

parser = argparse.ArgumentParser()
parser.add_argument("--role", required=True, help="SageMaker execution role ARN")
args = parser.parse_args()

session = sagemaker.Session()
os.makedirs("data", exist_ok=True)
synthetic_data().to_csv("data/tickets.csv", index=False)
train_s3 = session.upload_data("data", key_prefix="sla-breach/train")

estimator = SKLearn(
    entry_point="train.py",
    framework_version="1.2-1",
    instance_type="ml.m5.large",
    role=args.role,
    hyperparameters={"n-estimators": 150},
)
estimator.fit({"train": train_s3})

predictor = estimator.deploy(
    serverless_inference_config=ServerlessInferenceConfig(memory_size_in_mb=2048, max_concurrency=2)
)
# priority, queue_length, agents_online, hour
print("prediction:", predictor.predict([[1, 40, 5, 14]]))
print("Endpoint:", predictor.endpoint_name, "- delete it when done: predictor.delete_endpoint()")
