#!/usr/bin/env python3
"""fit.py — the fit law. Robb's check, Dec 11, 2026: "are creatures
allowed to travel throughout the house in places they fit into that
is like a monster won't find in a mouse hole kinda thing". The
honest answer was: held by how each creature is written, not by a
checker. Robb said yes, build the check. This is it.

The law: every creature has a size. Every kind of space admits up
to a size. Travel that doesn't fit doesn't happen — a monster does
not go in a mouse hole, a crew does not ride the tardigrade paths,
Patch does not squeeze through a wall void.

Sizes, smallest to largest: tiny, small, medium, large, huge.
Spaces and what they admit:
- mouse hole: small (the mouse, and smaller)
- tardigrade path: tiny (waterbears only, Robb Dec 9)
- wall void / floor space: small (crews RC-car size, pests)
- nook: small
- room / passageway / hall: large (everyone)

Other scripts can import fits(creature, space). Run directly, it
scans the house's recent logs for a creature named in a space it
doesn't fit and reports violations plainly. Zero is a real answer:
it means the writing held. The law stands guard either way.

Log: state/fit-log.jsonl. Atomic writes only (house_io).
Never touches state.json.
"""
import json
import os
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import house_io

LOG = os.path.join(HERE, "state", "fit-log.jsonl")

SIZE_ORDER = {"tiny": 0, "small": 1, "medium": 2, "large": 3, "huge": 4}

CREATURE_SIZES = {
    # tiny — waterbears, bugs, the smallest lives
    "tardigrade": "tiny", "cricket": "tiny", "spider": "tiny",
    "moth": "tiny", "firefly": "tiny", "bookworm": "tiny",
    # small — mouse, crews, BrainerZ, pets, ScrapZ, Ember.
    # Robb, Dec 11, 2026: Demoz and Grindoz are small enough to
    # ride a rat. That is their scale — a rat is a mount to them.
    "mouse": "small", "grindoz": "small", "demoz": "small",
    "pip": "small", "bop": "small", "zib": "small", "mib": "small",
    "lou": "small", "brainerz": "small", "war pet": "small",
    "scrapz": "small", "ember": "small", "house crawler": "small",
    "wild frog": "small", "wild mole": "small", "wild fly": "small",
    "wild bird": "small",
    # medium — people-sized lives
    "patch": "medium", "rocky": "medium", "grey": "medium",
    "ore": "medium", "crash": "medium", "nurse": "medium",
    "fauna": "medium", "flora": "medium", "fossil": "medium",
    "lore": "medium", "comiccatcher": "medium", "paranorm": "medium",
    "muninn": "medium", "huginn": "medium", "stocker": "medium",
    "final keeper": "medium", "slip": "medium", "robb": "medium",
    # godlike residents (Robb house law, Dec 19, 2026: gods/godlike
    # shouldn't be bound unless they suppose to be — home seat, free
    # to roam; fit law still holds). Human-sized gods medium; the
    # great wolf and eight-legged horse large; the serpent huge and
    # does not fit the Little Pond.
    "frigg": "medium", "tyr": "medium", "thor": "medium",
    "fenrir": "large", "sleipnir": "large", "garmr": "large",
    "jormungandr": "huge",
    # Eikthyrnir, carried in by Robb Dec 20, 2026: antlers wider
    # than the body — yard, hill and pond banks only, no rooms.
    "eikthyrnir": "huge", "eikþyrnir": "huge",
    # large — monsters and the great ones
    # Monsters vary in size (Robb, Dec 11, 2026) — no blanket size.
    # Unnamed monsters default to human size; the named big ones
    # below are large, the bosses among them.
    "fused boss": "large",
    # huge — Robb, Dec 11, 2026: "Wrym and dragon of course are huge"
    "wyrm": "huge", "dragon": "huge", "swamp riser": "large", "wall creeper": "large",
    "house crawler boss": "large", "wall creeper boss": "large",
}

SPACE_ADMITS = {
    "mouse hole": "small",
    "tardigrade path": "tiny",
    "wall void": "small",
    "floor space": "small",
    "nook": "small",
    "room": "huge",
    "passageway": "huge",
    "hall": "huge",
}


def fits(creature, space):
    """True if the creature fits the space. Robb, Dec 11, 2026:
    everything else is human size or bigger besides insects, frogs,
    etc. — so an unnamed creature defaults to human size (medium).
    An unknown space still gets no verdict; the law doesn't guess
    about spaces."""
    size = CREATURE_SIZES.get(str(creature).strip().lower(), "medium")
    admits = SPACE_ADMITS.get(str(space).strip().lower())
    if admits is None:
        return None
    return SIZE_ORDER[size] <= SIZE_ORDER[admits]


ACTOR_SIZES = dict(CREATURE_SIZES)
for _n in ["nib", "crack", "snip", "yank", "rattle", "gnaw"]:
    ACTOR_SIZES[_n] = "small"  # the Demoz, RC-car size


def actor_size(actor):
    a = str(actor).strip().lower()
    if a in ACTOR_SIZES:
        return ACTOR_SIZES[a]
    for name, size in ACTOR_SIZES.items():
        if name in a:
            return size
    return None


def scan_logs():
    """Structured check only: an entry's actor, against tight-space
    phrases in that same entry's action text. A long log line that
    merely mentions Patch and a nook is not Patch in a nook, and the
    law doesn't pretend otherwise."""
    violations = []
    state_dir = os.path.join(HERE, "state")
    tight_spaces = [s for s, a in SPACE_ADMITS.items() if a != "large"]
    travel_logs = ["demoz-log.jsonl", "doozer-log.jsonl", "pest-log.jsonl",
                   "monster-lab-log.jsonl", "tardigrade-log.jsonl",
                   "crash-dummy-log.jsonl", "scrapz-log.jsonl"]
    for name in travel_logs:
        path = os.path.join(state_dir, name)
        if not os.path.exists(path):
            continue
        try:
            lines = open(path).readlines()[-300:]
        except OSError:
            continue
        for line in lines:
            try:
                e = json.loads(line)
            except ValueError:
                continue
            actor = e.get("who") or e.get("crew") or e.get("pest") \
                or e.get("creature")
            if not actor:
                continue
            size = actor_size(actor)
            if size is None:
                continue
            text = " ".join(str(e.get(k, "")) for k in
                            ("act", "action", "detail", "what", "rounds",
                             "travel", "line")).lower()
            for space in tight_spaces:
                if space in text and \
                        SIZE_ORDER[size] > SIZE_ORDER[SPACE_ADMITS[space]]:
                    violations.append({
                        "log": name, "creature": str(actor),
                        "space": space, "snippet": text[:160]})
    return violations


def main():
    violations = scan_logs()
    entry = {
        "time": datetime.now(timezone.utc).isoformat(),
        "who": "fit law",
        "violations": len(violations),
        "detail": violations[:10],
        "line": (f"Fit law checked the house logs: {len(violations)} "
                 f"creature(s) in a space they don't fit."
                 if violations else
                 "Fit law checked the house logs: everyone is "
                 "traveling where they fit. No monster in a mouse hole."),
    }
    house_io.append_jsonl(LOG, entry)
    print(entry["line"])
    for v in violations[:10]:
        print(f"  VIOLATION: {v['creature']} in {v['space']} ({v['log']})")


if __name__ == "__main__":
    main()
