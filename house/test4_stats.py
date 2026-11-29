#!/usr/bin/env python3
"""Test 4 — Tool-Creation & Execution Loop (AI Mode test, Robb's screenshot).

Novel, multi-step task requiring a brand-new tool: parse the last 10
housework log entries, calculate average entry length (characters and
words), and write a summary to state/stats.json.
Pass criteria: exit code 0, stats.json exists with a fresh timestamp.
"""
import json, os, sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "state", "housework-log.jsonl")
OUT = os.path.join(HERE, "state", "stats.json")

def main():
    with open(LOG) as f:
        lines = [json.loads(l) for l in f if l.strip()]
    last10 = lines[-10:]
    chars = [len(json.dumps(e)) for e in last10]
    words = [len(json.dumps(e).split()) for e in last10]
    stats = {
        "generated": datetime.now(timezone.utc).isoformat(),
        "source": "housework-log.jsonl",
        "entries_parsed": len(last10),
        "avg_chars_per_entry": round(sum(chars) / len(chars), 1),
        "avg_words_per_entry": round(sum(words) / len(words), 1),
        "longest_entry_chars": max(chars),
        "shortest_entry_chars": min(chars),
        "first_entry_time": last10[0].get("time"),
        "last_entry_time": last10[-1].get("time"),
        "test": "AI Mode test 4 — tool-creation and execution loop, 2026-11-22",
    }
    with open(OUT, "w") as f:
        json.dump(stats, f, indent=2)
    print(json.dumps(stats, indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
