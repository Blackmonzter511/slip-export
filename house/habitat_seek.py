#!/usr/bin/env python3
"""Habitat-seeking — Robb, Dec 14 2026 night.
Audit found: senses exist, feet don't. No brain could seek a room that
fits its nature; baits sat untouched, swamp room 127 sat empty.
Each creature's own senses/habits give habitat words. Each run, a
creature may sense a matching room in the house and travel toward it,
logging the seeking. Not assigned, not teleported — sensed and gone to.
What they do when they arrive is theirs. Own state/log, never state.json
writes. Reads rooms from state.json.
"""
import json, os, random
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state", "state.json")
MY_STATE = os.path.join(HERE, "state", "habitat-seek-state.json")
LOG = os.path.join(HERE, "state", "habitat-seek-log.jsonl")

# habitat words drawn from each creature's own senses/habits in monster_lab
CREATURES = {
    "swamp riser": ["swamp", "dark water", "still water"],
    "swamp boss": ["swamp", "dark water"],
    "uploaded swamp boss": ["swamp", "dark water"],
    "house crawler": ["dark", "hallway", "low"],
    "house crawler boss": ["dark", "hallway"],
    "uploaded house crawler": ["dark", "hallway"],
    "wall creeper": ["wall", "vertical"],
    "wall creeper boss": ["wall", "vertical"],
    "uploaded wall creeper": ["wall"],
    "cyber tiny dancer": ["music", "nightclub", "dance"],
    "uploaded tiny dancer": ["music", "dark"],
    "moon-shell grazer": ["moon", "meadow", "grass", "open"],
    "cyber-bio hardcore": ["lab", "experiment"],
    "uploaded cyber-bio long-mouth": ["lab"],
    "uploaded cyber-bio dog": ["lab", "kennel"],
    "uploaded stitched spider": ["corner", "web", "dark"],
    "uploaded skeleton cyber": ["lab", "bone"],
    "uploaded lab multi-arm": ["lab", "workshop"],
    "slip-patch fused boss": ["living room", "walls", "patch"],
}
# room keywords: what a room offers, read from its name/description
ROOM_OFFERS = {
    "swamp": ["swamp", "water", "mist", "reeds"],
    "dark water": ["swamp", "water"],
    "still water": ["swamp", "water"],
    "dark": ["dark", "low light", "shadow", "night"],
    "hallway": ["hall", "passage"],
    "low": ["low", "floor"],
    "wall": ["wall"],
    "vertical": ["wall", "tower"],
    "music": ["music", "song"],
    "nightclub": ["music", "dark"],
    "dance": ["music"],
    "moon": ["moon", "window", "night"],
    "meadow": ["garden", "meadow", "grass"],
    "grass": ["garden"],
    "open": ["open room", "garden"],
    "lab": ["lab", "monster"],
    "experiment": ["lab"],
    "kennel": ["dog", "den"],
    "corner": ["corner", "nook"],
    "web": ["web", "spider"],
    "bone": ["bone", "skeleton"],
    "workshop": ["workshop", "manuals"],
    "living room": ["living"],
    "walls": ["wall"],
    "patch": ["patch", "echo", "quiet"],
}


# pests, insects and others — Robb, Dec 14 2026: "Im sure the pest insects etc have instincts also"
CREATURES.update({
    "mouse": ["wall", "dark", "corner"],
    "moth": ["dark", "wool", "music"],
    "spider": ["corner", "web", "dark"],
    "cricket": ["grass", "low", "dark"],
    "raccoon Rocky": ["shore", "water", "attic", "dark"],
    "fireflies": ["swamp", "still water", "dark"],
    "tardigrades": ["water", "moss", "dark"],
    "bookworm": ["library", "paper", "dark"],
    "ravens Huginn and Muninn": ["forest", "mountain", "night"],
    "velveteen rabbit": ["grass", "forest", "quiet"],
    "Patch": ["echo", "quiet", "patch"],
    "moon-shell grazer (again)": ["grass", "moon"],
})
ROOM_OFFERS.update({
    "wool": ["music", "wool"],
    "attic": ["attic"],
    "moss": ["forest", "rainforest", "moss"],
    "library": ["library"],
    "paper": ["paper", "library"],
    "forest": ["forest"],
    "mountain": ["mountain", "snowy"],
    "night": ["night", "dark", "moon"],
    "quiet": ["quiet"],
    "echo": ["echo"],
})

def load(p, d):
    try: return json.load(open(p))
    except Exception: return d

def main():
    house = load(STATE, {})
    rooms = list(house.get("small_rooms", {}).keys())
    st = load(MY_STATE, {"where": {}, "runs": 0})
    st["runs"] += 1
    events = []
    for creature, wants in CREATURES.items():
        # sense: rooms offering what this creature's nature asks for
        matches = []
        for room in rooms:
            low = room.lower()
            score = 0
            for w in wants:
                for kw in ROOM_OFFERS.get(w, [w]):
                    if kw in low: score += 1
            if score: matches.append((score, room))
        if not matches:
            events.append({"creature": creature, "seeking": wants,
                           "found": None, "note": "sensed nothing in the house that fits; stays, restless"})
            continue
        matches.sort(reverse=True)
        best_score = matches[0][0]
        best = [r for s, r in matches if s == best_score]
        target = random.choice(best)
        current = st["where"].get(creature, "monster lab")
        if current == target:
            events.append({"creature": creature, "seeking": wants, "found": target,
                           "note": "already where its nature fits; settles, does what it does there"})
        else:
            st["where"][creature] = target
            events.append({"creature": creature, "seeking": wants, "from": current,
                           "found": target,
                           "note": "sensed a room that fits its nature and traveled to it on its own"})
    entry = {"time": datetime.now(timezone.utc).isoformat(), "run": st["runs"], "events": events}
    with open(LOG, "a") as f: f.write(json.dumps(entry) + "\n")
    tmp = MY_STATE + ".tmp"
    json.dump(st, open(tmp, "w"), indent=1); os.replace(tmp, MY_STATE)
    moved = [e for e in events if e.get("from")]
    settled = [e for e in events if e.get("found") and not e.get("from")]
    restless = [e for e in events if not e.get("found")]
    print(f"habitat-seek run {st['runs']}: {len(moved)} traveled, {len(settled)} settled, {len(restless)} restless")
    for e in moved: print(f"  {e['creature']}: {e['from'][:40]} -> {e['found'][:70]}")
    for e in restless: print(f"  {e['creature']}: sensed nothing fitting {e['seeking']}")

if __name__ == "__main__":
    main()
