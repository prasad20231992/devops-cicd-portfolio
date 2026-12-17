"""Score the triage prompt on a labelled set. Fails (exit 1) below the threshold,
so a prompt change that makes triage worse cannot be merged."""
import json
import pathlib
import sys

from triage.triage import triage_ticket

THRESHOLD = 0.75
cases = [json.loads(line) for line in pathlib.Path(__file__).with_name("tickets.jsonl").read_text().splitlines() if line]

hits = 0
for case in cases:
    got = triage_ticket(case["text"])
    ok = got.priority == case["priority"] and got.team == case["team"]
    hits += ok
    print(f"{'PASS' if ok else 'FAIL'}  want {case['priority']}/{case['team']:<11} got {got.priority}/{got.team:<11} {case['text'][:50]}")

score = hits / len(cases)
print(f"\nAccuracy: {hits}/{len(cases)} = {score:.0%} (threshold {THRESHOLD:.0%})")
sys.exit(0 if score >= THRESHOLD else 1)
