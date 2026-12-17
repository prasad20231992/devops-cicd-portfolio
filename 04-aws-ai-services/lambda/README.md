# AWS Lambda – serverless functions (here: a ticket-triage API on Bedrock)

## What it is
You upload a function; AWS runs it when an event arrives (an HTTP request, an S3 upload, a queue message). There are no servers to patch, and you pay per request and per millisecond.

## Limits to remember
15-minute maximum run time, 10 GB memory, cold starts (the first call after idle is slower), and a 250 MB unzipped package (10 GB as a container image).

## This example
[`handler.py`](handler.py) receives `{"ticket": "..."}` from API Gateway or a Function URL, asks Claude on Bedrock to triage it, and returns JSON.

## Deploy (AWS CLI)
```bash
# 1. role: see ../iam (triage-lambda-role)
# 2. package: the Lambda Python runtime does not include the anthropic SDK
mkdir pkg && pip install "anthropic[bedrock]" -t pkg && cp handler.py pkg/
cd pkg && zip -r ../function.zip . && cd ..
# 3. create the function
aws lambda create-function --function-name ticket-triage \
  --runtime python3.12 --handler handler.lambda_handler --timeout 60 --memory-size 512 \
  --role arn:aws:iam::<ACCOUNT_ID>:role/triage-lambda-role --zip-file fileb://function.zip
# 4. give it a URL protected by IAM auth (never public for a paid API)
aws lambda create-function-url-config --function-name ticket-triage --auth-type AWS_IAM
# 5. test
aws lambda invoke --function-name ticket-triage \
  --payload '{"ticket":"Website down, 500 errors"}' --cli-binary-format raw-in-base64-out out.json && cat out.json
```
Cleanup: `aws lambda delete-function --function-name ticket-triage`.
In real projects, deploy Lambda with Terraform, SAM or CDK, not by hand.

## Interview questions
1. Lambda vs containers on EKS: how do you choose?
2. What is a cold start, and how do you reduce it? (Provisioned concurrency, smaller packages.)
3. How does Lambda get permission to call Bedrock? (Execution role, no keys in code.)
4. How do you handle a downstream service being slow? (Timeouts, retries, SQS dead-letter queue.)
