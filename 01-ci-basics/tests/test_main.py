import pytest

from app.main import app, sla_status


@pytest.fixture
def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok"}


@pytest.mark.parametrize(
    "priority,minutes,expected",
    [
        ("P1", 10, "within"),
        ("P1", 50, "at_risk"),
        ("P1", 61, "breached"),
        ("p2", 100, "within"),
        ("P3", 1500, "breached"),
    ],
)
def test_sla_status(priority, minutes, expected):
    assert sla_status(priority, minutes) == expected


def test_unknown_priority_returns_400(client):
    resp = client.get("/sla?priority=P9&minutes=5")
    assert resp.status_code == 400


def test_negative_minutes_rejected():
    with pytest.raises(ValueError):
        sla_status("P1", -1)
