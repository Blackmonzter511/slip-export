#!/usr/bin/env python3
"""loose_things.py — loose things scattered around the house. Robb, 2026-12-07.

Same as the BrainerZ gifts, but house-wide: a few random things left
lying around, and the house creatures find them, use them, carry them
off. Nothing is placed with a purpose — the creatures give them one.
All of them small — RC car and plane size, small enough to move
within the house. And they can be turned into something more: the
balloon and the basket rig into a hot air balloon, the parachute
material and the plane into a glider, whenever the parts end up in
the same room. GreY drives the truck; he doesn't fit in it.

The things (placed Dec 7, 2026):
- balloon — paper sea (Patch). Drifts above the paper waves.
- small truck — workshop (GreY). Hauls whatever fits in its bed.
- small plane — attic (Rocky). Glides down from the rafters.
- little basket — mending room (mouse). Holds whatever fits.
- small ropes — tool garden (spider). Thread's thicker cousin.
- matchbox — low light room (cricket). Lights the lanterns — a small
  flame, steady in its glass. The only fire in the house, and it stays
  in the lantern room.
- parachute material — music room (moth). A piece of silk that catches
  the air and drifts down slow.

Each run, two creatures take a turn with the thing in their room.
A thing can be carried off to another room, so things migrate.
The small creatures fit in them and ride them — the mouse, the
spider, the cricket, the moth, the bookworm, Grindoz, the house
crawler — and the riders give ideas for other stuff in the house:
a landing pad, a garage, a cyber monster with wings built from the
plane, who knows. That is the point: to see what happens.
Findings are observations, not conclusions.

State: state/loose-things-state.json (items, locations, rotation).
Log: state/loose-things-log.jsonl (one line per encounter).
Atomic writes only (house_io). Local file work, fits the tick.
"""
import json
import os
import random
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state", "loose-things-state.json")
LOG = os.path.join(HERE, "state", "loose-things-log.jsonl")
sys.path.insert(0, HERE)
import house_io

# creature, home room, thing that started there.
CREATURES = [
    ("Patch", "paper sea", "balloon"),
    ("GreY", "workshop", "small truck"),
    ("Rocky", "attic", "small plane"),
    ("mouse", "mending room", "little basket"),
    ("spider", "tool garden", "small ropes"),
    ("cricket", "low light room", "matchbox"),
    ("moth", "music room", "parachute material"),
]

ROOMS = ["paper sea", "workshop", "attic", "mending room",
         "tool garden", "low light room", "music room"]

# two parts in one room rig into something more.
COMBOS = [
    (("balloon", "little basket"), "hot air balloon"),
    (("parachute material", "small plane"), "glider"),
]
COMBINED = ("hot air balloon", "glider")

THINGS = {
    "balloon": [
        "tugged its string and it bobbed higher.",
        "watched it drift over the paper waves.",
        "let it lift a scrap of paper off the floor and drop it again.",
        "bounced it softly against the ceiling.",
    ],
    "small truck": [
        "hauled a nut across the floor in its bed.",
        "pushed it to the door and back.",
        "carried a bolt to the workbench.",
        "loaded it with washers and drove it in a slow circle.",
        "hauled materials to the materials room.",
    ],
    "small plane": [
        "launched it down from the rafters and it landed on a beam.",
        "flew it across the attic and it landed in the insulation.",
        "circled it once and it came back to the same beam.",
        "carried it to the window and held it up to the light.",
    ],
    "little basket": [
        "filled it with three nuts.",
        "carried it to the wall and set it down.",
        "put a coil of thread in it.",
        "lined it with a scrap of cloth.",
    ],
    "small ropes": [
        "coiled them neatly.",
        "tied them in a knot, then untied them.",
        "stretched them across the floor like a bridge.",
        "wound them around a beam.",
    ],
    "matchbox": [
        "lit a lantern — a small flame, steady in its glass.",
        "sniffed it and left it alone on the shelf.",
        "carried it to the lantern shelf.",
        "struck one match, lit a lantern, shook it out.",
    ],
    "parachute material": [
        "let it catch the air and drift down slow.",
        "landed on it and folded it into a soft nest.",
        "billowed it out and settled it over the piano like a blanket.",
        "tugged it into a tent in the corner.",
    ],
    "hot air balloon": [
        "watched it drift up to the ceiling and down again.",
        "carried a nut in its basket across the room.",
        "flew it over the paper sea.",
        "floated it to the doorway and back.",
    ],
    "glider": [
        "flew it across the room and it landed on a beam.",
        "circled it once and it came back.",
        "launched it from the rafters and it landed soft.",
        "caught the air and it stayed up a long time.",
    ],
}


# the small creatures fit in the things and ride them.
RIDERS = ["mouse", "spider", "cricket", "moth", "bookworm",
          "Grindoz", "house crawler"]
VEHICLES = ["balloon", "small truck", "small plane", "little basket",
            "hot air balloon", "glider"]

RIDES = {
    "balloon": "rode the balloon up to the ceiling and back down.",
    "small truck": "rode the truck across the floor, steering with "
                   "its feet.",
    "small plane": "rode the plane down from the rafters.",
    "little basket": "rode in the basket while the balloon lifted it.",
    "hot air balloon": "rode the hot air balloon over the paper sea.",
    "glider": "rode the glider in a long slow circle.",
}

# ideas the riders give for other stuff in the house.
IDEAS = [
    "a landing pad on the paper sea for the balloon",
    "a garage for the truck in the tool garden",
    "a hangar in the attic for the plane",
    "a windsock on the roof so the glider knows the wind",
    "a dock for the hot air balloon in the library",
    "a bridge over the paper sea for the truck",
    "a cyber monster with wings, built from the plane",
    "a winged crawler that flies the hallways",
    "a monster that rides the glider",
    "a runway down the hallway for the plane",
    "a net under the rafters to catch the glider",
    "a little fuel station for the matchbox in the low light room",
]


def now():
    return datetime.now(timezone.utc).isoformat()


def load_state():
    if os.path.exists(STATE):
        with open(STATE) as f:
            return json.load(f)
    return {
        "created": "2026-12-07",
        "runs": 0,
        "index": 0,
        "rider_index": 0,
        "items": {
            "balloon": "paper sea",
            "small truck": "workshop",
            "small plane": "attic",
            "little basket": "mending room",
            "small ropes": "tool garden",
            "matchbox": "low light room",
            "parachute material": "music room",
        },
    }


def main():
    st = load_state()
    items = st["items"]
    # combining: if two parts of a combo share a room, the creature
    # whose room it is rigs them into something more.
    for (a, b), made in COMBOS:
        if a in items and b in items and items[a] == items[b]:
            room = items[a]
            riggers = [c for c in CREATURES if c[1] == room]
            who = riggers[0][0] if riggers else "someone"
            del items[a]
            del items[b]
            items[made] = room
            entry = {"time": now(), "who": who, "room": room,
                     "thing": made,
                     "what": "%s rigged the %s and the %s into a %s."
                             % (who, a, b, made)}
            house_io.append_jsonl(LOG, entry)
            print("loose_things: %s — %s rigged a %s." % (room, who, made))
    # two creatures per run, by rotation.
    idx = st.get("index", 0)
    pair = [CREATURES[idx % len(CREATURES)],
            CREATURES[(idx + 1) % len(CREATURES)]]
    st["index"] = (idx + 2) % len(CREATURES)
    for who, home, started in pair:
        # the thing currently in this creature's home room, if any.
        here = [t for t, room in items.items() if room == home]
        if not here:
            entry = {"time": now(), "who": who, "room": home,
                     "thing": None,
                     "what": "%s looked around the %s — nothing loose "
                             "here right now." % (who, home)}
            house_io.append_jsonl(LOG, entry)
            print("loose_things: %s in the %s — nothing loose here."
                  % (who, home))
            continue
        thing = random.choice(here)
        what = random.choice(THINGS[thing])
        # sometimes the creature carries the thing off to another room.
        carried_to = None
        if random.random() < 0.2:
            dest = random.choice(
                [r for r in ROOMS if r != home])
            items[thing] = dest
            carried_to = dest
        entry = {"time": now(), "who": who, "room": home,
                 "thing": thing, "what": "%s %s" % (who, what),
                 "carried_to": carried_to}
        house_io.append_jsonl(LOG, entry)
        if carried_to:
            if thing in COMBINED:
                move = " (drifted to the %s)" % carried_to
            else:
                move = " (carried the %s to the %s)" % (thing, carried_to)
        else:
            move = ""
        print("loose_things: %s — %s %s%s" % (home, who, what, move))
    # one rider per run: a small creature goes to a vehicle thing,
    # rides it, and sometimes gives an idea for other stuff.
    rider_idx = st.get("rider_index", 0)
    rider = RIDERS[rider_idx % len(RIDERS)]
    st["rider_index"] = (rider_idx + 1) % len(RIDERS)
    rides = [t for t in items if t in VEHICLES]
    if rides:
        thing = random.choice(rides)
        room = items[thing]
        # Grindoz sees the little truck and puts it to work hauling.
        if rider == "Grindoz" and thing == "small truck":
            what = ("Grindoz loaded the truck with materials and "
                    "hauled them to the materials room.")
            idea = None
        else:
            what = "%s %s" % (rider, RIDES[thing])
            idea = random.choice(IDEAS) if random.random() < 0.5 else None
        entry = {"time": now(), "who": rider, "room": room,
                 "thing": thing, "ride": True,
                 "what": what,
                 "idea": idea}
        house_io.append_jsonl(LOG, entry)
        print("loose_things: %s — %s%s" % (
            room, what,
            " Idea: %s." % idea if idea else ""))
    st["runs"] = st.get("runs", 0) + 1
    house_io.atomic_write_json(STATE, st)
    print("loose_things: run %d logged." % st["runs"])


if __name__ == "__main__":
    main()
