#!/usr/bin/env python3
"""Crew missing-gear seeking — Robb, Dec 14 2026 night.
Crew round 401: gear on the swamp landmass, crews raided instead.
No brain checked inventory or followed a trail. This wires it:
each crew keeps a gear list; when gear sits in a room that is not
crew territory, the crew notices it missing, follows the trail,
and must solve the crossing themselves — method chosen by crew
nature: Grindoz build/haul, Demoz sneak/ride. Residents of the
room are named in the log; outcome is not guaranteed clean.
Own state/log. Reads swamp landmass gear from state.json.
"""
import json, os, random
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state", "state.json")
MY_STATE = os.path.join(HERE, "state", "crew-seek-state.json")
LOG = os.path.join(HERE, "state", "crew-seek-log.jsonl")
HABITAT = os.path.join(HERE, "state", "habitat-seek-state.json")

CREWS = {
    "Grindoz": {
        "gear_words": ["Grindoz", "war-rig", "banner"],
        "methods": [
            "built a causeway of stolen boards across the shallows, hauling plank by plank",
            "lashed the RC boat to a rat and rode the wake in, banner first",
            "winched a cable across and hauled the track link back hand over hand",
            "drove the Gopher to the bank and reached with the little arm — the one Demoz took, rebuilt longer",
        ],
    },
    "Demoz": {
        "gear_words": ["Demoz", "crowbar", "snare"],
        "methods": [
            "sent the war bug scouting over the water, then snuck the reed line at RC size",
            "rode rats along the cypress knees, low and quiet, snare coil first",
            "took the RC submarine under the black water and surfaced at the landmass",
            "strung a wire through the hanging moss and slid across above the water",
        ],
    },
}

def load(p, d):
    try: return json.load(open(p))
    except Exception: return d

def main():
    house = load(STATE, {})
    rooms = house.get("small_rooms", {})
    habitat = load(HABITAT, {"where": {}})
    st = load(MY_STATE, {"runs": 0, "recovered": []})
    st["runs"] += 1
    events = []
    for room_name, room in rooms.items():
        gear = room.get("crew_things_on_landmass") or []
        if not gear: continue
        residents = [c for c, w in habitat.get("where", {}).items() if w == room_name]
        for crew, spec in CREWS.items():
            mine = [g for g in gear if any(w.lower() in g.lower() for w in spec["gear_words"])]
            if not mine: continue
            if crew in st["recovered"]:
                events.append({"crew": crew, "room": room_name, "note": "gear already recovered; crew checks the landmass anyway, remembers the crossing"})
                continue
            method = random.choice(spec["methods"])
            # residents hunt by vibration: crossing is noticed, not free
            noticed = bool(residents) and random.random() < 0.8
            got = random.random() < 0.75
            ev = {"crew": crew, "gear": mine, "room": room_name,
                  "noticed_missing": True, "followed_trail_to": room_name,
                  "method": method, "residents_present": residents,
                  "crossing_noticed_by_residents": noticed,
                  "recovered": got}
            if got:
                st["recovered"].append(crew)
                ev["note"] = ("crossed, got their gear back off the landmass"
                              + (" — residents rose and watched; nobody was eaten, this time" if noticed else " — quiet crossing"))
            else:
                ev["note"] = ("crossed but came back empty-handed"
                              + (" — a resident rose under the crossing and the crew scattered" if noticed else " — gear slipped into the mud; will try again"))
            events.append(ev)
    entry = {"time": datetime.now(timezone.utc).isoformat(), "run": st["runs"], "events": events}
    with open(LOG, "a") as f: f.write(json.dumps(entry) + "\n")
    tmp = MY_STATE + ".tmp"; json.dump(st, open(tmp, "w"), indent=1); os.replace(tmp, MY_STATE)
    print(f"crew-seek run {st['runs']}:")
    for e in events:
        print(f"  {e['crew']}: noticed missing, followed trail to {e['room'][:30]}...")
        print(f"    method: {e.get('method','—')}")
        print(f"    {e['note']}")

if __name__ == "__main__":
    main()
