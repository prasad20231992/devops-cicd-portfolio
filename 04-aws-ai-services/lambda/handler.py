"""Lambda: POST {"ticket": "..."} -> triage JSON from Claude on Bedrock."""
import json

from anthropic import AnthropicBedrockMantle

client = AnthropicBedrockMantle(aws_region="us-east-1")  # created once, reused across warm calls

SCHEMA = {
    "type": "object",
    "properties": {
        "priority": {"type": "string", "enum": ["P1", "P2", "P3"]},
        "team": {"type": "string", "enum": ["L2_hosting", "L2_email", "billing", "security", "L1_general"]},
        "summary": {"type": "string"},
    },
    "required": ["priority", "team", "summary"],
    "additionalProperties": False,
}


def lambda_handler(event, context):
    body = event.get("body", event)
    if isinstance(body, str):
        body = json.loads(body or "{}")
    ticket = (body or {}).get("ticket", "").strip()
    if not ticket:
        return {"statusCode": 400, "body": json.dumps({"error": "ticket is required"})}

    response = client.messages.create(
        model="anthropic.claude-opus-5-5",
        max_tokens=1000,
        system="Triage hosting support tickets. P1 = full outage or security incident, P2 = degraded, P3 = questions.",
        output_config={"effort": "low", "format": {"type": "json_schema", "schema": SCHEMA}},
        messages=[{"role": "user", "content": ticket}],
    )
    if response.stop_reason == "refusal":
        return {"statusCode": 422, "body": json.dumps({"error": "request declined"})}
    text = next(b.text for b in response.content if b.type == "text")
    return {"statusCode": 200, "headers": {"Content-Type": "application/json"}, "body": text}
