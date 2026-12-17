"""Classify a support ticket with Claude and return structured JSON.

Output fields: category, priority (P1-P3), team, summary.
The JSON shape is enforced by the API (structured outputs), so the
pipeline never has to "hope" the model returns valid JSON.
"""
from __future__ import annotations

import json
import sys
from typing import Literal

import anthropic
from pydantic import BaseModel

MODEL = "claude-opus-5-5"

Category = Literal["dns", "email", "ssl", "billing", "hosting_down", "account_access", "other"]
Team = Literal["L2_hosting", "L2_email", "billing", "security", "L1_general"]


class Triage(BaseModel):
    category: Category
    priority: Literal["P1", "P2", "P3"]
    team: Team
    summary: str


SYSTEM = """You triage customer support tickets for a web hosting company.
Priority rules:
- P1: a live website, email service or payment flow is fully down, or a security incident.
- P2: degraded service or a problem with a workaround.
- P3: how-to questions, cosmetic issues, billing questions.
Route: dns/hosting_down -> L2_hosting, email -> L2_email, ssl or account_access with
suspected compromise -> security, billing -> billing, everything else -> L1_general.
Keep the summary under 20 words."""


def _schema() -> dict:
    schema = Triage.model_json_schema()
    schema["additionalProperties"] = False
    return schema


def triage_ticket(text: str, client: anthropic.Anthropic | None = None) -> Triage:
    client = client or anthropic.Anthropic()
    response = client.beta.messages.create(
        model=MODEL,
        max_tokens=2000,
        system=SYSTEM,
        output_config={
            "effort": "low",
            "format": {"type": "json_schema", "schema": _schema()},
        },
        # If a safety classifier declines, the API retries on a suitable model.
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        messages=[{"role": "user", "content": f"Ticket:\n{text}"}],
    )
    if response.stop_reason == "refusal":
        raise RuntimeError("model declined to triage this ticket")
    body = next(block.text for block in response.content if block.type == "text")
    return Triage.model_validate(json.loads(body))


if __name__ == "__main__":
    ticket = " ".join(sys.argv[1:]) or "My website shows a 500 error since 10 minutes, customers can't order."
    print(triage_ticket(ticket).model_dump_json(indent=2))
