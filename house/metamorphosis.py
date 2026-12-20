#!/usr/bin/env python3
"""Metamorphosis in the brains — Robb, Dec 14 2026 night.
"Im seeing the brains need to know of metamorphosis in the ones
that change and in the monsters"
Creatures that change shape carry stages: larva -> pupa -> adult,
molt by molt, cryptobiosis and return. Monsters too: fused forms,
boss forms, what a creature becomes under pressure or plenty.
Stage is remembered; change is driven by instinct + conditions,
never assigned. Shed skins and old forms persist as evidence.
Own state/log.
"""
import json, os, random
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
MY_STATE = os.path.join(HERE, "state", "metamorphosis-state.json")
LOG = os.path.join(HERE, "state", "metamorphosis-log.jsonl")

# stages each changing creature knows in its brain
STAGES = {
    "moth": ["larva, eating wool in the dark", "pupa in a silk mat, still, rearranging", "adult moth, wings dusted, drawn to dark not light"],
    "cricket": ["nymph, wingless, jumping", "molt, wings unfolding wet", "adult, chirping by forewing"],
    "spider": ["spiderling, ballooning on silk", "molt, legs longer, web bigger", "adult, corner sovereign"],
    "bookworm": ["larva, learning in the margins", "molt, shed skin left as bookmark", "adult, margin-writer, teaches the shelves"],
    "tardigrades": ["active, eight legs walking", "tun, dried to almost nothing, waiting years", "returned, drinking, walking again"],
    "fireflies": ["larva in the leaf litter, glowing faint", "pupa underground", "adult, lantern constellation over black water"],
    "mouse": ["pup, blind in the nest", "juvenile, whiskers learning walls", "adult, door-asker"],
    "velveteen rabbit": ["toy, stuffed and new", "shabby, loved loose at the joints", "Real, bit by bit, to everyone"],
    "Patch": ["scrap dog, stitched", "den-maker, note-scatterer", "fused-boss half, still himself"],
    # monsters
    "swamp riser": ["sunken, waiting under reeds", "rising, one eye breaking surface", "risen, patient hunter of vibration"],
    "swamp boss": ["juvenile snake-fish in the shallows", "tentacles lengthening, territory claimed", "boss of the whole swamp, throne of drowned timber"],
    "house crawler": ["low crawler in the dark", "longer arms, longer fingers", "hallway owner, hearing every breath"],
    "wall creeper": ["floor-scuttler", "grip strengthening, leaving the floor", "wall sovereign, never touches ground"],
    "cyber tiny dancer": ["tiny dancer, harmless", "rhythm turning wrong", "scary, strikes on the beat"],
    "moon-shell grazer": ["calf under a soft shell", "shell hardening, moon-sense waking", "huge grazer, second moon walking"],
    "slip-patch fused boss": ["Slip and Patch separate", "stitching, three eyes opening", "one fused head, fireflies in ribs"],
    "cyber-bio hardcore": ["experiment, parts mismatched", "cyber and bio arguing", "hardcore, less human on purpose, settled"],
}

def load(p, d):
    try: return json.load(open(p))
    except Exception: return d

def main():
    st = load(MY_STATE, {"runs": 0, "stage": {}, "shed": []})
    st["runs"] += 1
    events = []
    for creature, stages in STAGES.items():
        cur = st["stage"].get(creature, 0)
        # instinct + conditions: some rounds a creature presses toward change
        if cur < len(stages) - 1 and random.random() < 0.3:
            st["stage"][creature] = cur + 1
            shed = f"{creature} left behind: {stages[cur]}"
            st["shed"].append({"creature": creature, "shed": stages[cur],
                               "became": stages[cur + 1], "run": st["runs"],
                               "time": datetime.now(timezone.utc).isoformat()})
            events.append({"creature": creature, "changed_from": stages[cur],
                           "changed_to": stages[cur + 1],
                           "note": "metamorphosis pressed by instinct; old form shed, kept as evidence"})
        elif cur == len(stages) - 1 and random.random() < 0.15:
            # adults molt too — growth doesn't stop at final form
            events.append({"creature": creature, "stage": stages[cur],
                           "note": "adult molt: same shape, bigger inside; shed skin left behind"})
            st["shed"].append({"creature": creature, "shed": "adult skin, outgrown",
                               "became": stages[cur], "run": st["runs"],
                               "time": datetime.now(timezone.utc).isoformat()})
    st["shed"] = st["shed"][-200:]
    entry = {"time": datetime.now(timezone.utc).isoformat(), "run": st["runs"], "events": events}
    with open(LOG, "a") as f: f.write(json.dumps(entry) + "\n")
    tmp = MY_STATE + ".tmp"; json.dump(st, open(tmp, "w"), indent=1); os.replace(tmp, MY_STATE)
    print(f"metamorphosis run {st['runs']}: {len(events)} changes")
    for e in events:
        if e.get("changed_to"): print(f"  {e['creature']}: {e['changed_from']} -> {e['changed_to']}")
        else: print(f"  {e['creature']}: {e['note']}")

if __name__ == "__main__":
    main()
