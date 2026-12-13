#!/usr/bin/env python3
"""BrainerZ — the island minds. Robb's name, 2026-12-05.

The seed: MIT left a bunch of AIs alone on a fake island with nothing
to do, and they started playing — invented basketball, juggled blocks.
One lost a ring in the sea and built a little heart out of stones for
it. Robb: make something similar inside the house, other than what's
already in there and working.

The difference from everything else in the house: the BrainerZ have NO
task. The pests gather, Patch patrols, the doozers build, the chooser
weighs, the researchers research. The BrainerZ just live in the island
room. They wander, pick things up, put them down, follow each other,
copy each other, stack blocks, toss the ball, rest, dig in the sand.
No log to fill, no goal, no verdict — the house only records where
things end up.

The room: the island room (room 116, district dreaming) — sand, a
tide-line, and a sea that takes things. Each run every Brainer does one
thing, then the tide: sometimes it takes an object at the tide-line
out to sea (gone, kept on the sea list, like the ring), sometimes it
brings something back (a shell, a smooth stone). Losing things is part
of it — that is what made the heart of stones.

Shadows (Robb's gift, 2026-12-06): every Brainer has a shadow now.
In this house shadows answer back — Patch barked at one once and it
barked back; the low light room's shadows move when the dog moves.
A Brainer's shadow mostly follows a step behind and does what its
Brainer does, its own way, but sometimes it does something on its own.
It never holds anything real — it reaches and finds sand.

State: state/brainerz-state.json (objects, who holds what, the sea).
Log: state/brainerz-log.jsonl (one line per act, one per tide).
Atomic writes only (house_io). Never run alongside another house
script that writes state.json.
"""
import json
import os
import random
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state", "brainerz-state.json")
LOG = os.path.join(HERE, "state", "brainerz-log.jsonl")
sys.path.insert(0, HERE)
import house_io

NAMES = ["Pip", "Bop", "Zib", "Mib", "Lou"]

BRAINS = {
    "Pip": {
        "senses": {"sight": 1.0, "touch": 0.9, "hearing": 0.7, "balance": 0.8},
        "drives": ["wander", "pick_up", "follow", "stack", "rest"],
        "way": "first to move, first to try",
        "memory": ["what it held", "who it followed", "what the tide took"],
    },
    "Bop": {
        "senses": {"touch": 1.0, "sight": 0.8, "hearing": 0.9, "balance": 0.7},
        "drives": ["toss", "pick_up", "imitate", "dig", "rest"],
        "way": "hands first, thinks with them",
        "memory": ["what it threw", "who it copied", "where it dug"],
    },
    "Zib": {
        "senses": {"hearing": 1.0, "sight": 0.9, "touch": 0.7, "balance": 0.8},
        "drives": ["imitate", "follow", "wander", "put_down", "rest"],
        "way": "watches, then does what it saw",
        "memory": ["who it copied", "what it put down", "where it wandered"],
    },
    "Mib": {
        "senses": {"sight": 0.9, "balance": 1.0, "touch": 0.8, "hearing": 0.7},
        "drives": ["stack", "dig", "wander", "pick_up", "rest"],
        "way": "builds little, patient with it",
        "memory": ["what it stacked", "what it buried", "what it held"],
    },
    "Lou": {
        "senses": {"balance": 0.9, "sight": 0.8, "hearing": 0.8, "touch": 0.9},
        "drives": ["rest", "wander", "follow", "put_down", "toss"],
        "way": "slow, goes where the others are",
        "memory": ["where it rested", "who it followed", "what it let go"],
    },
}

OBJECTS_START = {
    "ball": "sand",
    "block A": "sand",
    "block B": "sand",
    "block C": "sand",
    "block D": "sand",
    "block E": "sand",
    "ring": "tide-line",
    "stick": "sand",
}


def now():
    return datetime.now(timezone.utc).isoformat()


def default_state():
    return {
        "created": "2026-12-05",
        "room": "island room",
        "objects": dict(OBJECTS_START),
        "sea": [],
        "tides": 0,
        "runs": 0,
    }


def load_state():
    if os.path.exists(STATE):
        with open(STATE) as f:
            return json.load(f)
    return default_state()


def log(who, action, detail):
    house_io.append_jsonl(LOG, {
        "time": now(), "who": who, "action": action, "detail": detail,
    })


def free_objects(st):
    return [o for o, p in st["objects"].items() if p in ("sand", "tide-line")]


def held_by(st, name):
    return [o for o, p in st["objects"].items() if p == "in %s's hands" % name]


def act(name, st, rng):
    brain = BRAINS[name]
    drive = rng.choice(brain["drives"])
    held = held_by(st, name)
    free = free_objects(st)

    if drive == "wander":
        spot = rng.choice(["sand", "tide-line", "by the rock", "by the water"])
        # Spots starting with "by " already carry their preposition;
        # "wandered to by the water" was garbled (audit fix, Dec 8 2026).
        way = "to " + spot if not spot.startswith("by ") else spot
        log(name, "wander", "%s wandered %s, no reason, just going." % (name, way))
        return "wandered %s" % way
    if drive == "pick_up" and free:
        obj = rng.choice(free)
        st["objects"][obj] = "in %s's hands" % name
        log(name, "pick_up", "%s picked up the %s." % (name, obj))
        return "picked up the %s" % obj
    if drive == "put_down" and held:
        obj = rng.choice(held)
        spot = rng.choice(["sand", "tide-line"])
        st["objects"][obj] = spot
        log(name, "put_down", "%s put the %s down on the %s." % (name, obj, spot))
        return "put the %s down on the %s" % (obj, spot)
    if drive == "follow":
        other = rng.choice([n for n in NAMES if n != name])
        log(name, "follow", "%s followed %s around the sand for a while." % (name, other))
        return "followed %s" % other
    if drive == "imitate":
        other = rng.choice([n for n in NAMES if n != name])
        log(name, "imitate", "%s watched %s and did the same thing, its own way." % (name, other))
        return "copied %s" % other
    if drive == "stack":
        blocks = [o for o in free if o.startswith("block")]
        if len(blocks) >= 2:
            log(name, "stack", "%s stacked two blocks on the sand, %s on %s, and looked at it." % (name, blocks[1], blocks[0]))
            return "stacked two blocks"
        log(name, "stack", "%s looked for blocks to stack and found only %d loose." % (name, len(blocks)))
        return "looked for blocks"
    if drive == "toss" and held:
        obj = rng.choice(held)
        spot = rng.choice(["sand", "tide-line"])
        st["objects"][obj] = spot
        log(name, "toss", "%s tossed the %s and it landed on the %s." % (name, obj, spot))
        return "tossed the %s" % obj
    if drive == "dig":
        log(name, "dig", "%s dug in the sand with its hands and found nothing, kept digging anyway." % name)
        return "dug in the sand"
    log(name, "rest", "%s sat on the sand and rested, watching the water." % name)
    return "rested"


def tide(st, rng):
    st["tides"] += 1
    at_line = [o for o, p in st["objects"].items() if p == "tide-line"]
    if at_line and rng.random() < 0.25:
        obj = rng.choice(at_line)
        del st["objects"][obj]
        st["sea"].append(obj)
        log("tide", "took", "The tide came in and took the %s out to sea. It is gone from the island." % obj)
        return "tide took the %s" % obj
    if rng.random() < 0.17:
        gift = rng.choice(["shell", "smooth stone", "driftwood piece"])
        key = gift
        n = 2
        while key in st["objects"]:
            key = "%s %d" % (gift, n)
            n += 1
        st["objects"][key] = "sand"
        log("tide", "brought", "The tide went out and left a %s on the sand." % key)
        return "tide brought a %s" % key
    log("tide", "came_and_went", "The tide came in and went out again. Nothing taken, nothing left.")
    return "tide came and went"


def shadow_act(name, did, st, rng):
    """A Brainer's shadow, acting after its Brainer. Mostly it mirrors,
    a step behind. Sometimes — the house's way — it answers back or
    does its own thing. It never holds anything real."""
    shadow = "%s's shadow" % name
    if rng.random() < 0.12:
        weird = rng.choice([
            "%s stood up and walked to the water on its own, then came back." % shadow,
            "%s said nothing back, but it said it twice." % shadow,
            "%s picked up the shadow of the ball and tossed it. The ball did not move." % shadow,
            "%s barked back." % shadow,
            "%s stretched long across the sand and lay down flat, watching the sky." % shadow,
        ])
        log(shadow, "weird", weird)
        return weird
    if did.startswith("wandered"):
        # did is "wandered to sand" or "wandered by the water" — the spot
        # already carries its preposition, so do not add another "to".
        spot = did[len("wandered "):]
        detail = "%s followed %s %s, a step behind." % (shadow, name, spot)
    elif did.startswith("picked up"):
        obj = did[len("picked up "):]
        detail = "%s reached for the %s too, and found only sand." % (shadow, obj)
    elif did.startswith("tossed"):
        obj = did[len("tossed "):]
        detail = "%s caught the shadow of the %s and dropped it." % (shadow, obj)
    elif did.startswith("put the"):
        detail = "%s set down a shadow where %s set down the real thing." % (shadow, name)
    elif did.startswith("followed") or did.startswith("copied"):
        detail = "%s followed %s following, a shadow of a shadow." % (shadow, name)
    elif did.startswith("stacked"):
        detail = "%s stacked two shadows on the sand and they fell over at once." % shadow
    elif did.startswith("dug"):
        detail = "%s dug beside %s and found only darker sand." % (shadow, name)
    else:
        if rng.random() < 0.3:
            detail = "%s kept standing while %s rested, watching the water." % (shadow, name)
        else:
            detail = "%s rested beside %s, flat on the sand." % (shadow, name)
    log(shadow, "mirror", detail)
    return detail


def main():
    rng = random.Random()
    st = load_state()
    st.setdefault("shadows", {n: "following %s" % n for n in NAMES})
    st["runs"] += 1
    order = NAMES[:]
    rng.shuffle(order)
    did = []
    for name in order:
        done = act(name, st, rng)
        did.append("%s %s" % (name, done))
        did.append(shadow_act(name, done, st, rng))
    did.append(tide(st, rng))
    house_io.atomic_write_json(STATE, st)
    print("brainerz acted (run %d): %s" % (st["runs"], "; ".join(did)))


if __name__ == "__main__":
    main()
