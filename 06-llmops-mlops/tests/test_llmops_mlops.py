import numpy as np
import pytest

from llmops.guardrails import check_output, mask_pii
from llmops.registry import list_versions, load_prompt
from llmops.telemetry import cost_usd, track
from mlops.drift import psi, verdict


def test_prompt_versions_load():
    assert list_versions() == ["v1", "v2"]
    p = load_prompt("triage", "v1")
    assert p["version"] == "v1" and p["system"]


def test_missing_prompt_version():
    with pytest.raises(FileNotFoundError):
        load_prompt("triage", "v99")


def test_pii_is_masked():
    text, counts = mask_pii("Mail me at jane.doe@example.com or call 9876543210, card 4111 1111 1111 1111")
    assert "example.com" not in text and "9876543210" not in text and "4111" not in text
    assert counts == {"EMAIL": 1, "CARD": 1, "PHONE": 1}


def test_output_guardrail():
    assert check_output({"priority": "P1", "team": "security"}) == []
    assert len(check_output({"priority": "P0", "team": "marketing"})) == 2


def test_cost_and_telemetry(capsys):
    assert cost_usd("claude-opus-5-5", 1_000_000, 0) == 4.0
    with track("claude-opus-5-5", "v2") as rec:
        rec.update(input_tokens=1000, output_tokens=100)
    assert '"status": "ok"' in capsys.readouterr().out


def test_drift_detects_shift():
    rng = np.random.default_rng(1)
    base = rng.normal(0, 1, 5000)
    assert verdict(psi(base, rng.normal(0, 1, 2000))) == "stable"
    assert verdict(psi(base, rng.normal(1.5, 1, 2000))) == "retrain"
