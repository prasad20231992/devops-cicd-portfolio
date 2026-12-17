# Amazon Bedrock – foundation models as an API

## What it is
Bedrock gives you models such as Claude through an AWS API. AWS runs the GPUs; you pay per token. Your data stays in your AWS account boundary and access is controlled with IAM.

## When to use it
- **Use it** for chat, summarisation, classification, extraction, RAG and agents, when the work fits a strong general model.
- **Use SageMaker instead** for training or hosting *your own* model (for example a fraud model trained on your data).

## Main Bedrock features to know
| Feature | What it does |
|---|---|
| Model access | Per-model access in the console (Bedrock → Model access). Ask for it first. |
| Playground | Try prompts in the console with no code. |
| Knowledge Bases | Managed RAG: point it at S3 documents and it chunks, embeds and stores them in a vector store, then retrieves at query time. |
| Agents | The model calls your APIs (Lambda) to complete multi-step tasks. |
| Guardrails | Filters for harmful content, PII masking, denied topics, grounding checks. |
| Model evaluation | Compare models or prompts on your own dataset. |
| Provisioned throughput | Reserved capacity for steady high volume. |
| CloudWatch metrics | Invocations, latency, token counts, throttles. |

## Step by step
1. Console → Bedrock → **Model access** → request an Anthropic Claude model.
2. Try it in the **Playground**.
3. Run [`invoke_claude.py`](invoke_claude.py) (below).
4. Wrap it in Lambda: see [../lambda](../lambda/).
5. Add a **Guardrail** and pass its ID in the request (Bedrock docs → Guardrails).

```bash
pip install "anthropic[bedrock]"
export AWS_REGION=us-east-1          # credentials come from aws configure / SSO
python invoke_claude.py "Summarise: customer says the site has been down since 9am"
```

`invoke_claude.py` uses Anthropic's official SDK with its Bedrock client, which talks to Bedrock with your AWS credentials. You can do the same with `boto3` (`bedrock-runtime` → `converse`); the Anthropic SDK gives the same request shape as the direct Claude API.

## Cost and cleanup
On-demand use is pay per token, with nothing to clean up. Knowledge Bases create a vector store (OpenSearch Serverless) that **charges per hour even when idle**, so delete it after practice.

## Interview questions
1. Bedrock vs SageMaker: when do you choose which?
2. How do you keep customer data safe? (IAM, VPC endpoints/PrivateLink, Guardrails PII masking, no training on your data.)
3. What is RAG, and how do Knowledge Bases implement it?
4. How do you control cost? (Smaller models for simple tasks, caching, max tokens, budgets, per-team tagging.)
5. How do you monitor an LLM app in production? (CloudWatch, invocation logging, eval sets, latency and refusal rates.)
