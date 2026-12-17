"""A/B eval: run prompt v1 and v2 on the same labelled set and compare.

Needs ANTHROPIC_API_KEY. Exits 1 if the candidate (v2) scores lower than the baseline (v1).
"""
import json
import pathlib
import sys

import anthropic

from llmops.guardrails import check_output, mask_pii
from llmops.registry import load_prompt
from llmops.telemetry import track

SCHEMA = {
    "type": "object",
    "properties": {
        "priority": {"type": "string", "enum": ["P1", "P2", "P3"]},
        "team": {"type": "string", "enum": ["L2_hosting", "L2_email", "billing", "security", "L1_general"]},
    },
    "required": ["priority", "team"],
    "additionalProperties": False,
}

client = anthropic.Anthropic()
cases = [json.loads(x) for x in pathlib.Path(__file__).with_name("cases.jsonl").read_text().splitlines() if x]


def run(version: str) -> float:
    prompt = load_prompt("triage", version)
    hits = 0
    for case in cases:
        text, _ = mask_pii(case["text"])
        with track(prompt["model"], version) as rec:
            resp = client.beta.messages.create(
                model=prompt["model"],
                max_tokens=1000,
                system=prompt["system"],
                output_config={"effort": prompt.get("effort", "low"),
                               "format": {"type": "json_schema", "schema": SCHEMA}},
                betas=["server-side-fallback-2026-07-01"],
                fallbacks="default",
                messages=[{"role": "user", "content": text}],
            )
            rec.update(input_tokens=resp.usage.input_tokens, output_tokens=resp.usage.output_tokens,
                       stop_reason=resp.stop_reason)
        if resp.stop_reason == "refusal":
            continue
        result = json.loads(next(b.text for b in resp.content if b.type == "text"))
        if not check_output(result) and result["priority"] == case["priority"] and result["team"] == case["team"]:
            hits += 1
    return hits / len(cases)


if __name__ == "__main__":
    baseline, candidate = run("v1"), run("v2")
    print(f"\nv1 (baseline) = {baseline:.0%}   v2 (candidate) = {candidate:.0%}")
    sys.exit(0 if candidate >= baseline else 1)
