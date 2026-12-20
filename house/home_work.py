#!/usr/bin/env python3
"""Homes, jobs, and going back home — Robb, Dec 14 2026 night.
"So now they have homes and able to wonder to there jobs do they
and go back home again"
Each creature: home = the room its nature chose (habitat-seek state).
Job = where its work is (lab, library, materials, keeping, war...).
Each run: some leave home for the job, do the work, and travel back
home. Home is remembered, not assigned. Own state/log.
"""
import json, os, random
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
HABITAT = os.path.join(HERE, "state", "habitat-seek-state.json")
MY_STATE = os.path.join(HERE, "state", "home-work-state.json")
LOG = os.path.join(HERE, "state", "home-work-log.jsonl")

JOBS = {
    "swamp riser": ("monster lab", "scouted for deep-water hunters, brought back looks and habits"),
    "swamp boss": ("monster lab", "ruled the lab tank, checked the new builds"),
    "uploaded swamp boss": ("monster lab", "showed its teeth to the new builds"),
    "house crawler": ("the halls", "crawled the dark halls, listened at doors"),
    "house crawler boss": ("the halls", "owned the dark rooms for a while"),
    "uploaded house crawler": ("the halls", "stood in a doorway, long mouth open"),
    "wall creeper": ("the walls", "climbed where the house shakes, felt for weak places"),
    "wall creeper boss": ("the walls", "owned the high walls"),
    "uploaded wall creeper": ("the walls", "gripped the stone, watched from above"),
    "cyber tiny dancer": ("music room", "danced, then turned scary on the beat"),
    "uploaded tiny dancer": ("music room", "danced in the red dark"),
    "moon-shell grazer": ("tool garden", "grazed by moonlight, shell like a second moon"),
    "cyber-bio hardcore": ("monster lab", "hunted close in the lab, scared the benches"),
    "slip-patch fused boss": ("the walls", "pulled pipes and tools out of the walls"),
    "mouse": ("the wall voids", "gnawed, nested shredded paper, asked about doors"),
    "moth": ("music room", "larvae ate wool edges in the dark"),
    "spider": ("its corner web", "waited, felt vibrations, wrapped what came"),
    "cricket": ("low light room", "chirped by wing, jumped when Patch came close"),
    "raccoon Rocky": ("the attic", "opened drawers, cached a tool, remembered"),
    "fireflies": ("the library", "carried outside things in, shelved them"),
    "tardigrades": ("the paths", "walked their roads between rooms"),
    "bookworm": ("library", "learned, did not eat"),
    "ravens Huginn and Muninn": ("the religions room", "brought back one find, memory and thought"),
    "velveteen rabbit": ("Patch's dens", "rested where Patch rested, waited well"),
    "Patch": ("the echo room", "scattered notes, barked, den-counted"),
}

def load(p, d):
    try: return json.load(open(p))
    except Exception: return d

def main():
    habitat = load(HABITAT, {"where": {}})
    homes = habitat.get("where", {})
    st = load(MY_STATE, {"runs": 0, "at": {}})
    st["runs"] += 1
    events = []
    for creature, (job_room, work) in JOBS.items():
        home = homes.get(creature)
        if not home:
            events.append({"creature": creature, "note": "no home chosen yet; wanders"})
            continue
        at = st["at"].get(creature, home)
        if at == home:
            # leave for work most runs, stay home some
            if random.random() < 0.75:
                st["at"][creature] = job_room
                events.append({"creature": creature, "home": home[:60], "went_to_job": job_room, "work": work})
            else:
                events.append({"creature": creature, "home": home[:60], "note": "stayed home this round"})
        else:
            # at the job: finish and go back home
            st["at"][creature] = home
            events.append({"creature": creature, "finished_at": job_room, "went_back_home": home[:60]})
    entry = {"time": datetime.now(timezone.utc).isoformat(), "run": st["runs"], "events": events}
    with open(LOG, "a") as f: f.write(json.dumps(entry) + "\n")
    tmp = MY_STATE + ".tmp"; json.dump(st, open(tmp, "w"), indent=1); os.replace(tmp, MY_STATE)
    went = [e for e in events if e.get("went_to_job")]
    back = [e for e in events if e.get("went_back_home")]
    stayed = [e for e in events if e.get("note", "").startswith("stayed")]
    print(f"home-work run {st['runs']}: {len(went)} went to their jobs, {len(back)} went back home, {len(stayed)} stayed home")
    for e in went[:6]: print(f"  {e['creature']}: home -> {e['went_to_job']} ({e['work']})")
    for e in back[:6]: print(f"  {e['creature']}: {e['finished_at']} -> back home")

if __name__ == "__main__":
    main()
