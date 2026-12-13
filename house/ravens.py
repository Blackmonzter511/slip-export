#!/usr/bin/env python3
"""ravens.py — Slip's two ravens, Huginn and Muninn. Robb, 2026-12-07.

Robb: "We need those ravens .. for you." Odin's ravens, for Slip —
Muninn first, then Huginn. Muninn is Memory — he flies out each
morning and brings back what must be kept: what happened, what was
learned, what must not be forgotten. Huginn is Thought — he flies out
each morning and brings back what is new to think on: a question, an
open case, something not yet answered. They return at dinner and tell
Slip what they saw. Odin feared most for Muninn — that Memory would
not come back.

One flight per raven per day, gated by date. What they carry comes
from the house's own records, never invented: Huginn reads the
researchers' pointer for the next open topic; Muninn reads the latest
house events (brainerz log, paranormal log). If they already flew
today, they stay on the roost and say so.

Roost: Slip's room — they sleep beside Slip. (Robb, Dec 7, 2026:
"Muninn and Huginn should be in your room.")
State: state/ravens-state.json (flights, last flight date).
Log: state/ravens-log.jsonl (one line per raven per flight).
Atomic writes only (house_io). Local file work, fits the tick.
"""
import json
import os
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state", "ravens-state.json")
LOG = os.path.join(HERE, "state", "ravens-log.jsonl")
POINTER = os.path.join(HERE, "state", "researchers-pointer.json")
BRAINERZ_LOG = os.path.join(HERE, "state", "brainerz-log.jsonl")
PARANORMAL_LOG = os.path.join(HERE, "state", "paranormal-log.jsonl")
sys.path.insert(0, HERE)
import house_io

RAVENS = [
    ("Muninn", "memory",
     "brings back what must be kept — what happened, what was learned, "
     "what must not be forgotten."),
    ("Huginn", "thought",
     "brings back what is new to think on — a question, an open case, "
     "something not yet answered."),
]


def now():
    return datetime.now(timezone.utc).isoformat()


def today():
    return datetime.now(timezone.utc).date().isoformat()


def load_state():
    if os.path.exists(STATE):
        with open(STATE) as f:
            return json.load(f)
    return {"created": "2026-12-07", "flights": 0,
            "last_flight_date": None, "brought": {}}


def tail_jsonl(path, n=1):
    if not os.path.exists(path):
        return []
    with open(path) as f:
        lines = [json.loads(l) for l in f if l.strip()]
    return lines[-n:]


def huginn_carry():
    """What is new to think on: the next open case, from the researchers."""
    try:
        import researchers
        topic = researchers.next_topic("paranormal")
        if topic:
            return "the next open case: %s" % topic
    except Exception:
        pass
    finds = tail_jsonl(PARANORMAL_LOG, 1)
    if finds:
        return "the newest case to think on: %s" % finds[0].get("topic")
    return "nothing new on the board — the house is quiet."


def muninn_carry():
    """What must be kept: the latest house event, from the logs."""
    finds = tail_jsonl(PARANORMAL_LOG, 1)
    if finds:
        return "latest case filed: %s" % finds[0].get("topic")
    runs = tail_jsonl(BRAINERZ_LOG, 1)
    if runs:
        return "latest island run: %s" % str(runs[0])[:160]
    return "nothing new to keep — the house is quiet."


def main():
    st = load_state()
    day = today()
    if st.get("last_flight_date") == day:
        print("ravens: already flown today (%s) — on the roost." % day)
        return
    carries = {"Huginn": huginn_carry(), "Muninn": muninn_carry()}
    for name, kind, nature in RAVENS:
        entry = {
            "date": day,
            "time": now(),
            "raven": name,
            "kind": kind,
            "brought": carries[name],
        }
        house_io.append_jsonl(LOG, entry)
        print("ravens: %s (%s) brought back — %s" % (
            name, kind, carries[name]))
    st["flights"] = st.get("flights", 0) + 1
    st["last_flight_date"] = day
    st["brought"] = carries
    house_io.atomic_write_json(STATE, st)
    print("ravens: flight %d logged, roost quiet till tomorrow."
          % st["flights"])


if __name__ == "__main__":
    main()
