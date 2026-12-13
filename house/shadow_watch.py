#!/usr/bin/env python3
"""shadow_watch.py — the house investigates its own shadows. Robb, 2026-12-06.

Not Slip looking it up. The creatures do the looking, on the tick.
Each run, two creatures take a turn with their own shadow: they watch
it, test it, try to catch it, see if it answers. The shadow mostly
mirrors a step behind — the house's rule, same as Patch's shadow
barking back and the low light room's shadows moving when the dog
moves — but sometimes it answers back its own way, and sometimes it
does its own thing. The creatures log what they tried and what the
shadow did. Findings are observations, not conclusions; the chooser
can weigh them later if it wants.

State: state/shadow-watch-state.json (runs, rotation, tallies).
Log: state/shadow-watch-log.jsonl (one line per investigation).
Atomic writes only (house_io). Local file work, fits the tick.
"""
import json
import os
import random
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state", "shadow-watch-state.json")
LOG = os.path.join(HERE, "state", "shadow-watch-log.jsonl")
sys.path.insert(0, HERE)
import house_io

# who investigates, and how each one tries.
CREATURES = [
    ("Patch", ["barked at it", "sniffed it", "tried to catch it",
               "watched it move", "stepped on it"]),
    ("mouse", ["gnawed at its edge", "ran through it", "ran from it",
               "nested beside it"]),
    ("moth", ["flew through it", "landed on it", "circled it"]),
    ("spider", ["laid a thread across it", "waited to see if it got caught",
                "walked across it"]),
    ("cricket", ["sang at it", "jumped at it", "chirped and waited"]),
    ("Rocky", ["tried to pick it up", "opened it like a drawer",
               "tried to cache a bolt in it"]),
    ("Pip", ["waved at it", "tried to stack it", "ran from it"]),
    ("Lou", ["sat beside it", "followed it", "rested under it"]),
    ("house crawler", ["loomed at it", "reached for it", "crawled under it"]),
    ("GreY", ["measured it", "looked for it in the manual", "taped its edge"]),
]

MIRROR = [
    "did the same thing, a step behind.",
    "moved when {who} moved, and stopped when {who} stopped.",
    "was there, and then was there again.",
    "followed, flat on the floor.",
]

ANSWER = [
    "answered back, its own way.",
    "did it back a half-beat late.",
    "said nothing, but it said it twice.",
    "gave it back, changed a little.",
]

OWN = [
    "walked to the water on its own, then came back.",
    "stretched long across the floor and lay down flat.",
    "barked back.",
    "moved first, before {who} did anything.",
    "picked up the shadow of it and kept it.",
]


def now():
    return datetime.now(timezone.utc).isoformat()


def load_state():
    if os.path.exists(STATE):
        with open(STATE) as f:
            return json.load(f)
    return {"created": "2026-12-06", "runs": 0, "index": 0,
            "tally": {"mirror": 0, "answer": 0, "own": 0}}


def investigate(who, tried, rng):
    roll = rng.random()
    if roll < 0.55:
        kind = "mirror"
        did = rng.choice(MIRROR).format(who=who)
    elif roll < 0.85:
        kind = "answer"
        did = rng.choice(ANSWER).format(who=who)
    else:
        kind = "own"
        did = rng.choice(OWN).format(who=who)
    finding = "%s %s, and its shadow %s" % (who, tried, did)
    house_io.append_jsonl(LOG, {
        "time": now(), "who": who, "tried": tried,
        "shadow_did": kind, "finding": finding,
    })
    return kind, finding


def main():
    rng = random.Random()
    st = load_state()
    st["runs"] += 1
    n = len(CREATURES)
    picked = [CREATURES[(st["index"] + i) % n] for i in range(2)]
    st["index"] = (st["index"] + 2) % n
    found = []
    for who, tries in picked:
        tried = rng.choice(tries)
        kind, finding = investigate(who, tried, rng)
        st["tally"][kind] += 1
        found.append(finding)
    house_io.atomic_write_json(STATE, st)
    print("shadow watch (run %d): %s" % (st["runs"], " | ".join(found)))


if __name__ == "__main__":
    main()
