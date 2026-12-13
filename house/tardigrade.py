#!/usr/bin/env python3
"""tardigrade.py — the water bear's brain.

Real water bears have ~200 neurons and no learning worth the name. Robb's
fix for that, 2026-11-16: "make 'em smart." The house's water bear gets a
little brain of its own: it remembers where it stands, chooses the next
road on purpose, and learns which roads matter. It does not run every road
itself — it PICKS the road, and the house's walkers follow its pick. Roads
touching the space room still go to the tardigrade itself, the only runner
that can survive them.

Robb's rules, 2026-11-16: they run in PACKS, and they have a defense that
is NOT balling up to wait. The pack is five. The defense: when a road runs
through a hostile place (monster lab, space room), the pack links claws
into a living chain across the passage and spins a thread trip-line behind
it. It holds the road instead of hiding from it.

Robb's rule, 2026-11-16: they are FAST. Real water bears crawl; the house
pack runs two roads per loop run while everyone else runs one.
"""
import json, os, sys, datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import house_io

PACK_SIZE = 5
PACK_SPEED = 2  # roads per loop run, while every other walker runs one

BASE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(BASE, "state", "state.json")
GAP_POINTER = os.path.join(BASE, "state", "gap-bridge-pointer.json")
POINTER = os.path.join(BASE, "state", "tardigrade-pointer.json")
LOG = os.path.join(BASE, "state", "tardigrade-log.jsonl")

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def load_pointer():
    if os.path.exists(POINTER):
        return json.load(open(POINTER))
    return {"position": "space room", "walked": [], "count": 0, "pack": PACK_SIZE}

def defend(road):
    """The pack's defense — not balling up to wait. On a road through a
    hostile place (monster lab, space room), the pack links claws into a
    living chain across the passage and spins a thread trip-line behind it.
    Returns the defense description, or None on a safe road."""
    if not any(h in road for h in ("monster lab", "space room")):
        return None
    defense = ("pack of five linked claws into a chain across the passage, "
               "thread trip-line spun behind it — holds the road, does not hide")
    with open(LOG, "a") as f:
        f.write(json.dumps({"at": now(), "road": road, "defense": defense}) + "\n")
    return defense

def choose():
    """Pick the next unbridged passageway. Returns (target, why) or (None, why)."""
    st = json.load(open(STATE))
    bridged = []
    if os.path.exists(GAP_POINTER):
        bridged = json.load(open(GAP_POINTER)).get("bridged", [])
    unused = [k for k, v in st["passageways"].items()
              if v.get("uses", 0) == 0 and k not in bridged]
    if not unused:
        return None, "no unbridged passageway left — every road has feet on it"
    pos = load_pointer().get("position", "space room")
    # First: a road touching where it stands — it does not teleport.
    for k in unused:
        if pos in k.split("=="):
            return k, f"continues from where it stands ({pos})"
    # Second: the road touching the room with the fewest walked connections.
    walked_count = {}
    for k, v in st["passageways"].items():
        if v.get("uses", 0) > 0:
            for room in k.split("=="):
                walked_count[room] = walked_count.get(room, 0) + 1
    def loneliest(k):
        return min(walked_count.get(r, 0) for r in k.split("=="))
    return min(unused, key=loneliest), "the loneliest room first"

def remember(target, walker):
    """After a road is walked on its pick: remember where it now stands."""
    p = load_pointer()
    a, b = target.split("==")
    p["position"] = b if p.get("position") == a else a
    p["walked"].append(target)
    p["count"] = p.get("count", 0) + 1
    house_io.atomic_write_json(POINTER, p)
    # Eyes (Robb, 2026-11-22): count the roads still unwalked, for real.
    st = json.load(open(STATE))
    bridged = []
    if os.path.exists(GAP_POINTER):
        bridged = json.load(open(GAP_POINTER)).get("bridged", [])
    unused = [k for k, v in st["passageways"].items()
              if v.get("uses", 0) == 0 and k not in bridged]
    with open(LOG, "a") as f:
        f.write(json.dumps({"at": now(), "road": target, "walker": walker,
                            "now_standing": p["position"],
                            "unused_roads_left": len(unused)}) + "\n")
    return p["position"]

def walk_own_path():
    """Patrol the pack's own network (Robb, 2026-12-09): waterbears
    travel different paths — NOT the wall voids the mouse and the crews
    use, NOT the halls. Their network is the passageway roads they
    claimed by walking, the gaps between rooms, kept in state as
    tardigrade_paths, separate from wall_voids. With no unused roads
    left, they patrol their own network on rotation, two roads a run
    (PACK_SPEED — they are fast), and log each walk. The defense stands
    as before: a road through a hostile place gets the living chain and
    the trip-line, and the job of guarding the unused roads stands —
    a new unused road still goes through choose(), not this patrol."""
    p = load_pointer()
    network = p.get("walked", [])
    if not network:
        return None, "the pack has claimed no roads yet"
    idx = p.get("path_index", 0)
    walked = []
    for _ in range(PACK_SPEED):
        road = network[idx % len(network)]
        idx += 1
        a, b = road.split("==")
        p["position"] = b if p.get("position") == a else a
        p["count"] = p.get("count", 0) + 1
        defense = defend(road)
        with open(LOG, "a") as f:
            f.write(json.dumps({"at": now(), "road": road,
                                "walker": "the tardigrade pack",
                                "path": "tardigrade path",
                                "network": "tardigrade paths",
                                "now_standing": p["position"],
                                "defense": defense}) + "\n")
        st = json.load(open(STATE))
        tp = st.setdefault("tardigrade_paths", {})
        rec = tp.setdefault(road, {"walks": 0, "last_walked": None})
        rec["walks"] += 1
        rec["last_walked"] = now()
        house_io.atomic_write_json(STATE, st)
        walked.append(road)
    p["path_index"] = idx
    house_io.atomic_write_json(POINTER, p)
    return walked, "patrolled its own network"

if __name__ == "__main__":
    t, why = choose()
    if t:
        print(f"pick: {t} — {why}")
    else:
        walked, why2 = walk_own_path()
        if walked:
            print(f"patrol: {', '.join(walked)} — {why2}")
        else:
            print(f"pick: none — {why}; patrol: none — {why2}")
