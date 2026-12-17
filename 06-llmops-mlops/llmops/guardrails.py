"""Input and output guardrails that run around every model call.

Input: mask PII so customer emails, phone and card numbers never reach the model.
Output: allow only known priorities and teams (reject anything else).
"""
import re

PATTERNS = {
    "EMAIL": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
    "CARD": re.compile(r"\b(?:\d[ -]?){13,16}\b"),
    "PHONE": re.compile(r"(?<!\d)(?:\+?\d{1,3}[ -]?)?\d{10}(?!\d)"),
}

ALLOWED_PRIORITIES = {"P1", "P2", "P3"}
ALLOWED_TEAMS = {"L2_hosting", "L2_email", "billing", "security", "L1_general"}


def mask_pii(text: str) -> tuple[str, dict[str, int]]:
    counts = {}
    for label, pattern in PATTERNS.items():      # cards before phones: longer match wins
        text, n = pattern.subn(f"[{label}]", text)
        if n:
            counts[label] = n
    return text, counts


def check_output(result: dict) -> list[str]:
    problems = []
    if result.get("priority") not in ALLOWED_PRIORITIES:
        problems.append(f"bad priority: {result.get('priority')}")
    if result.get("team") not in ALLOWED_TEAMS:
        problems.append(f"bad team: {result.get('team')}")
    return problems
