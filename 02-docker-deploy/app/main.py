"""A tiny service-status API used to learn CI.

Endpoints:
  GET /health          -> {"status": "ok"}
  GET /sla?minutes=N   -> tells you whether a ticket is inside its SLA
"""
from flask import Flask, jsonify, request

app = Flask(__name__)

SLA_MINUTES = {"P1": 60, "P2": 240, "P3": 1440}


def sla_status(priority: str, minutes_open: int) -> str:
    """Return 'within', 'at_risk' (last 20%) or 'breached'."""
    limit = SLA_MINUTES.get(priority.upper())
    if limit is None:
        raise ValueError(f"unknown priority: {priority}")
    if minutes_open < 0:
        raise ValueError("minutes_open cannot be negative")
    if minutes_open > limit:
        return "breached"
    if minutes_open >= limit * 0.8:
        return "at_risk"
    return "within"


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/sla")
def sla():
    try:
        priority = request.args.get("priority", "P3")
        minutes = int(request.args.get("minutes", "0"))
        return jsonify(priority=priority, status=sla_status(priority, minutes))
    except ValueError as err:
        return jsonify(error=str(err)), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
