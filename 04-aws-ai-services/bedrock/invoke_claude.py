"""Call Claude on Amazon Bedrock with Anthropic's SDK.

Needs: pip install "anthropic[bedrock]", AWS credentials, Bedrock model access.
"""
import sys

from anthropic import AnthropicBedrockMantle

client = AnthropicBedrockMantle(aws_region="us-east-1")

prompt = " ".join(sys.argv[1:]) or "Explain what Amazon Bedrock is in two sentences."

response = client.messages.create(
    model="anthropic.claude-opus-5-5",   # Bedrock model IDs carry the "anthropic." prefix
    max_tokens=1000,
    output_config={"effort": "low"},     # simple task, so low effort keeps it fast and cheap
    messages=[{"role": "user", "content": prompt}],
)

if response.stop_reason == "refusal":
    print("The model declined this request.")
else:
    print("".join(b.text for b in response.content if b.type == "text"))
    print(f"\n[tokens in={response.usage.input_tokens} out={response.usage.output_tokens}]")
