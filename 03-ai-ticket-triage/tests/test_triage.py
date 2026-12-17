"""Unit tests run offline: the Claude client is replaced by a fake."""
import json
from types import SimpleNamespace

import pytest
from pydantic import ValidationError

from triage.triage import Triage, triage_ticket


class FakeClient:
    def __init__(self, payload: dict | None, stop_reason: str = "end_turn"):
        self.calls = []
        text = json.dumps(payload) if payload else ""
        self._response = SimpleNamespace(
            stop_reason=stop_reason,
            content=[SimpleNamespace(type="text", text=text)],
        )
        self.beta = SimpleNamespace(messages=SimpleNamespace(create=self._create))

    def _create(self, **kwargs):
        self.calls.append(kwargs)
        return self._response


GOOD = {"category": "hosting_down", "priority": "P1", "team": "L2_hosting", "summary": "Site returns 500"}


def test_returns_validated_model():
    result = triage_ticket("site down", client=FakeClient(GOOD))
    assert isinstance(result, Triage)
    assert result.priority == "P1"


def test_request_uses_structured_output_schema():
    fake = FakeClient(GOOD)
    triage_ticket("site down", client=fake)
    fmt = fake.calls[0]["output_config"]["format"]
    assert fmt["type"] == "json_schema"
    assert fmt["schema"]["additionalProperties"] is False


def test_refusal_raises():
    with pytest.raises(RuntimeError):
        triage_ticket("x", client=FakeClient(None, stop_reason="refusal"))


def test_invalid_category_rejected():
    bad = dict(GOOD, category="weather")
    with pytest.raises(ValidationError):
        triage_ticket("x", client=FakeClient(bad))
