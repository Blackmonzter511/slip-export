#!/usr/bin/env python3
"""mounts.py — the new mount creatures. Robb, 2026-12-08.

All the bugs and things in his pictures we don't have — frog, mole,
flying bug, bird — made and given jobs in the house, so they take
part in everything. The riders in the pictures are wrong; the mounts
are right, and the crews build their own versions — ideas in mind,
not copies, same rule as the machines.

These are the WILD ones, living their jobs in the house. When a crew
catches one it becomes a war pet, taught its job by its catcher
(doozer.py, demoz.py). The wild ones keep their own minds, like the
house pests do — the crews catch wild ones, no mount is given.

- frog — paper sea. Courier: hops loads across rooms, carries riders.
- mole — dark nooks. Digger: digs tunnels between rooms, opens ways.
- fly — attic. Airlift: a big flying bug that carries riders and loads
  over fences and walls.
- bird — attic. Scout: flies over the house, sees what's happening,
  brings word back.

Each run, two mounts by rotation do their job in a real room. Now
and then one's job crosses a crew's work — the fly carries a Grindoz
rider over a fence, the mole digs a tunnel a Grindoz uses, the bird
spots a stolen part and tells where it is, the frog hops a load to
the workshop. The mounts never decide a war outcome: no fence gets
broken here, that stays with the crews' own logs.

State: state/mounts-state.json (runs, rotation).
Log: state/mounts-log.jsonl (one line per job done).
Atomic writes only (house_io). Local file work, fits the tick.
"""
import json
import os
import random
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state", "mounts-state.json")
LOG = os.path.join(HERE, "state", "mounts-log.jsonl")
STATE_JSON = os.path.join(HERE, "state", "state.json")
sys.path.insert(0, HERE)
import house_io

# mount, home room, job.
MOUNTS = [
    ("frog", "paper sea", "courier — hops loads across rooms, "
     "carries riders"),
    ("mole", "dark nooks", "digger — digs tunnels between rooms, "
     "opens ways"),
    ("fly", "attic", "airlift — a big flying bug that carries riders "
     "and loads over fences and walls"),
    ("bird", "attic", "scout — flies over the house, sees what's "
     "happening, brings word back"),
]

FALLBACK_ROOMS = ["paper sea", "workshop", "attic", "dark nooks",
                  "tool garden", "music room", "mending room",
                  "low light room", "library", "hallway"]

JOBS = {
    "frog": [
        "hopped a load of washers across the %s, its cargo rack "
        "bouncing.",
        "carried a Grindoz rider across the %s, bouncing.",
        "hopped a bolt to the workshop from the %s.",
        "ferried a nut across the paper sea to the %s.",
        "hopped a load of thread to the mending room from the %s.",
    ],
    "mole": [
        "dug a tunnel under the wall of the %s.",
        "opened a new way between the dark nooks and the %s.",
        "dug a tunnel a Grindoz used to get to the %s.",
        "shifted a pile of dirt out of the way in the %s.",
    ],
    "fly": [
        "carried a Grindoz rider over the fence around the small "
        "{machine}, over the %s.",
        "flew a load of washers over the wall into the %s.",
        "carried a little guy over the hallway into the %s.",
        "buzzed over the %s with a rider, looking down at the war.",
    ],
    "bird": [
        "flew over the house and scouted the %s from above.",
        "spotted a stolen part in the %s and told the Grindoz where "
        "it is.",
        "circled the %s twice and came back with word.",
        "watched the Demoz from above the %s and brought word back.",
    ],
}


# Annoying chaos (Robb, 2026-12-08): the mounts annoy everything
# living in the house — except the crews. The Grindoz and the Demoz
# ride them and cause it; everyone else puts up with it.
ANNOYED = ["Patch", "Rocky", "the mouse", "the moth", "the spider",
           "the cricket", "the bookworm", "the house crawler",
           "the Nurse", "GreY", "OrE", "the wyrm", "the dragon",
           "Muninn", "Huginn", "FauNa", "FloRa", "FosSil", "LorE",
           "ComicCatcher", "ParaNorm", "StocKeR", "the Keeper"]

ANNOYS = {
    "frog": ["splashed %s on the way past",
             "hopped right through %s's work and scattered it",
             "soaked %s with paper-sea water"],
    "mole": ["dug a tunnel under %s's feet",
             "collapsed a shelf %s was using",
             "left a pile of dirt in %s's way"],
    "fly": ["buzzed right past %s's ear",
            "dropped a washer on %s's head",
            "blew %s's papers everywhere with its wings"],
    "bird": ["swooped low over %s and startled them",
             "dropped a twig on %s",
             "screeched right over %s's head"],
}


def now():
    return datetime.now(timezone.utc).isoformat()


def rooms():
    try:
        with open(STATE_JSON) as f:
            return list(json.load(f).get("small_rooms", {}).keys())
    except Exception:
        return FALLBACK_ROOMS


def load_state():
    if os.path.exists(STATE):
        with open(STATE) as f:
            return json.load(f)
    return {"created": "2026-12-08", "runs": 0, "index": 0}


def standing_machine_name():
    # A random standing Grindoz machine, short name — the fly rides over
    # a real fenced machine, not a hardcoded one (audit fix, Dec 8 2026:
    # the fly's line always named the small Gopher, even when it broke).
    try:
        with open(os.path.join(HERE, "state", "grindoz-machines.json")) as f:
            machines = [m for m in json.load(f)
                        if m.get("status") == "standing"]
    except Exception:
        machines = []
    if not machines:
        return "Gopher"
    name = random.choice(machines)["name"]
    return name[4:] if name.startswith("the ") else name


def main():
    st = load_state()
    all_rooms = rooms()
    idx = st.get("index", 0)
    pair = [MOUNTS[idx % len(MOUNTS)],
            MOUNTS[(idx + 1) % len(MOUNTS)]]
    st["index"] = (idx + 2) % len(MOUNTS)
    for mount, home, job in pair:
        room = random.choice(all_rooms)
        line = random.choice(JOBS[mount])
        if "{machine}" in line:
            line = line.format(machine=standing_machine_name())
        what = line % room
        # Annoying chaos (Robb, 2026-12-08): the mounts annoy everything
        # living in the house — except the crews.
        annoyed = None
        if random.random() < 0.5:
            annoyed = random.choice(ANNOYED)
            what = "%s, and %s" % (what.rstrip("."),
                                   random.choice(ANNOYS[mount]) % annoyed)
        entry = {"time": now(), "who": mount, "room": room,
                 "job": job, "annoyed": annoyed,
                 "what": "the %s %s" % (mount, what)}
        house_io.append_jsonl(LOG, entry)
        print("mounts: the %s — %s" % (mount, what))
    st["runs"] = st.get("runs", 0) + 1
    house_io.atomic_write_json(STATE, st)
    print("mounts: run %d logged." % st["runs"])


if __name__ == "__main__":
    main()
