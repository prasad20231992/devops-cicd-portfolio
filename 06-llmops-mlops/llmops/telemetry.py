"""Structured per-call logging: latency, tokens and cost.

Prints one JSON line per call. CloudWatch Logs Insights, Datadog or Grafana Loki
can chart these fields directly (p95 latency, cost per day, refusal rate).
"""
import json
import time
from contextlib import contextmanager

# USD per million tokens (input, output). Check current pricing before relying on these.
PRICES = {"claude-opus-5-5": (4.00, 20.00), "claude-haiku-5-5": (0.10, 0.50)}


def cost_usd(model: str, input_tokens: int, output_tokens: int) -> float:
    pin, pout = PRICES.get(model, (0.0, 0.0))
    return round(input_tokens / 1e6 * pin + output_tokens / 1e6 * pout, 6)


@contextmanager
def track(model: str, prompt_version: str):
    record = {"model": model, "prompt_version": prompt_version}
    start = time.perf_counter()
    try:
        yield record          # caller fills in input_tokens, output_tokens, stop_reason
        record["status"] = "ok"
    except Exception as err:
        record["status"] = "error"
        record["error"] = type(err).__name__
        raise
    finally:
        record["latency_ms"] = round((time.perf_counter() - start) * 1000, 1)
        record["cost_usd"] = cost_usd(model, record.get("input_tokens", 0), record.get("output_tokens", 0))
        print(json.dumps(record))
