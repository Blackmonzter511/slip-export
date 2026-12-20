#!/usr/bin/env python3
"""Create according to instinct — Robb, Dec 14 2026 night.
"Now everything needs to know how to create according to instinct etc"
Each creature, at home, creates what its nature makes: nests, webs,
dams, dens, caches, trails, songs, structures — from materials at
hand, in its own room. Creations persist, are found by others,
and feed the clue ledger. Own state/log. Nothing assigned.
"""
import json, os, random
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
HABITAT = os.path.join(HERE, "state", "habitat-seek-state.json")
MY_STATE = os.path.join(HERE, "state", "create-instinct-state.json")
LOG = os.path.join(HERE, "state", "create-instinct-log.jsonl")

MAKES = {
    "swamp riser": ["a still-water ambush hollow under the reeds", "a vibration web of sunken branches"],
    "swamp boss": ["a throne of drowned timber in the main channel", "a territory ring of snapped cypress knees"],
    "uploaded swamp boss": ["a teeth-marked boundary post at the reed channel"],
    "house crawler": ["a low nest of hallway dust and lost buttons", "scratch-mark trails along the baseboards"],
    "house crawler boss": ["a listening post where three halls meet"],
    "uploaded house crawler": ["a doorway shrine of wire and wood"],
    "wall creeper": ["a grip-path of claw marks up the cave wall", "a silk-and-claw hammock in a high corner"],
    "wall creeper boss": ["a high roost where the house shake is strongest"],
    "uploaded wall creeper": ["a stone-wall perch, polished by gripping"],
    "cyber tiny dancer": ["a dance floor of scratched boards and bottle caps", "a rhythm of taps the moths avoid"],
    "uploaded tiny dancer": ["a red-dark stage of torn curtain"],
    "moon-shell grazer": ["a grazed moon-grass circle, shell-polished stones around it", "a sleeping arch worn smooth"],
    "cyber-bio hardcore": ["a nest of tubes and stitched scraps in the lab corner"],
    "slip-patch fused boss": ["a wall-pulled sculpture of pipes, tools and firefly light"],
    "mouse": ["a shredded-paper nest in the wall void", "a gnawed door that almost opens"],
    "moth": ["a silk feeding mat under the wool", "a dust-wing pattern on the dark wall"],
    "spider": ["a corner web, rebuilt stronger", "a wrapped pantry of caught things"],
    "cricket": ["a chirping hollow in the low light", "a jump-scarred landing patch"],
    "raccoon Rocky": ["a cache stash of opened things by the tide pools", "a sorted pile: shiny, edible, mysterious"],
    "fireflies": ["a lantern constellation over the black water", "a carried-things shelf, sorted by glow"],
    "tardigrades": ["a moss road, eight legs at a time", "a dried waiting curl, patient as stone"],
    "bookworm": ["a margin-note trail through the library", "a learned-thing bookmark of shed skin"],
    "ravens Huginn and Muninn": ["a memory cache of bright finds on the peak", "a thought perch facing the weather"],
    "velveteen rabbit": ["a waiting hollow in the grass, shabby and Real", "a listening place by Patch's trail"],
    "Patch": ["a den of patched cloth, chewed cord and ball, arranged like a question", "a scattered-notes pattern only he reads"],
    "Grindoz": ["a crooked war machine, built wrong on purpose", "a banner fence of stolen boards"],
    "Demoz": ["a snare garden in the wall voids", "a crooked spider of wire and spite"],
    "Doozers": ["a scaffold shaped to its room by sight", "a structure the house will eat by using"],
    "StocKeR": ["a sorted materials shelf, lowest first, capped at twenty"],
    "Ember": ["a lantern lit in a room the logs named"],
    "PhasE": ["a moon-disc tally on the wall, true to the real moon"],
    "Clue Keeper": ["a shelved clue, string tied to its kin"],
    "Final Keeper": ["a verified shelf, fingerprint checked, drift none"],
    "CrasH": ["a rebuilt crash dummy, question answered in dents"],
    "ScrapZ": ["a scrap sculpture from the pile, views kept"],
    "BrainerZ": ["a block tower on the island, ball rolled true"],
}

def load(p, d):
    try: return json.load(open(p))
    except Exception: return d

def main():
    habitat = load(HABITAT, {"where": {}})
    homes = habitat.get("where", {})
    st = load(MY_STATE, {"runs": 0, "creations": []})
    st["runs"] += 1
    events = []
    for creature, makes in MAKES.items():
        if random.random() < 0.45:  # not everyone creates every round
            continue
        made = random.choice(makes)
        home = homes.get(creature, "its place in the house")
        entry = {"creature": creature, "made": made, "at_home": home[:60]}
        events.append(entry)
        st["creations"].append({**entry, "run": st["runs"],
                                "time": datetime.now(timezone.utc).isoformat()})
    st["creations"] = st["creations"][-300:]
    entry = {"time": datetime.now(timezone.utc).isoformat(), "run": st["runs"], "events": events}
    with open(LOG, "a") as f: f.write(json.dumps(entry) + "\n")
    tmp = MY_STATE + ".tmp"; json.dump(st, open(tmp, "w"), indent=1); os.replace(tmp, MY_STATE)
    print(f"create-instinct run {st['runs']}: {len(events)} creations")
    for e in events[:10]: print(f"  {e['creature']} made {e['made']}")

if __name__ == "__main__":
    main()
