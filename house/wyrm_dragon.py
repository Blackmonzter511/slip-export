#!/usr/bin/env python3
"""The wyrm and the dragon — Robb's idea, 2026-11-15. Corrected 2026-11-15: not a seeker.

All religious stuff from everywhere needs someone or something to find
it and bring it back, the way fireflies bring outside science in.
The wyrm and the dragon are that someone. A wyrm and a dragon, not a seeker — they are the religious gatherers, BOTH of them. Robb's correction, 2026-11-15: the humanoids are the manuals/tools side, the wyrm and the dragon are the religious gatherers. Guarding is not their job — finding and bringing back is.
a scout for the religions room.

How it works:
- It keeps a rotation of traditions to look for: Norse, Native
  American, the Bible, Buddha, monks, religious books and works,
  gods old and new, and whatever else Robb names.
- Each run it picks the next tradition it has not looked for yet,
  and the run (the agent) goes out, finds one real thing from it,
  and brings it back to the religions room.
- Finds are logged to state/wyrm-dragon-log.jsonl: time, tradition, what
  was found, where it came from, and where it was put.
- Pointer in state/wyrm-dragon-pointer.json so it does not repeat itself.

It finds real things, not made-up ones. If it cannot verify a find,
it says so and brings back nothing that run.
"""
import json, os, sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))

sys.path.insert(0, HERE)
import house_io
STATE = os.path.join(HERE, "state")
LOG = os.path.join(STATE, "wyrm-dragon-log.jsonl")
POINTER = os.path.join(STATE, "wyrm-dragon-pointer.json")


# The wyrm and the dragon's brains — Robb's rule, 2026-11-15:
# their brains must be able to function to find everything,
# as far back as it goes. No time limit. Oldest sources first.
WYRM_DRAGON_BRAIN = {
    "memory": "reaches as far back as it goes — oldest sources, ancient texts, carvings, oral tradition, no time limit",
    "senses": "smell of old paper and stone first, sight of the oldest record second, hearing of the oldest telling third",
    "reach": "Vedic texts, the Eddas, the Bible, temple carvings, cave walls — back to the first telling",
    "scout": "goes out, finds the oldest true thing, brings it back",
    "action": "dig deep, carry back, drop in the religions room, fly on",
}

TOPICS = [
    "Norse gods, old and new",
    "Native American beliefs",
    "the Bible",
    "Buddha and Buddhism",
    "monks",
    "religious books and works",
    "gods and their abilities, old and new",
    "what people hold sacred",
]

def now():
    return datetime.now(timezone.utc).isoformat()

def load_pointer():
    try:
        with open(POINTER) as f:
            return json.load(f)
    except FileNotFoundError:
        return {"finds": 0, "last_topics": []}

def save_pointer(p):
    house_io.atomic_write_json(POINTER, p)

def main():
    p = load_pointer()
    done = p["last_topics"]
    # A mission from Robb jumps the rotation: the wyrm and the dragon
    # go after it next. A mission runs until they have brought back a
    # lot on it (Robb, Dec 8 2026) — then it ends on its own and the
    # normal rotation resumes. The count comes from the log, so the
    # mission cannot be forgotten or ended early.
    mission = p.get("mission") or {}
    if mission and not mission.get("done"):
        wanted = int(mission.get("finds_wanted", 10))
        have = 0
        try:
            with open(LOG) as f:
                for line in f:
                    if not line.strip():
                        continue
                    try:
                        e = json.loads(line)
                    except ValueError:
                        continue
                    # Normalized match (audit fix, Dec 8 2026): a find logged
                    # with a slightly different tradition string used to
                    # strand the mission forever. Case and spaces no longer
                    # decide the count.
                    if str(e.get("tradition", "")).strip().lower() == mission["topic"].strip().lower():
                        have += 1
        except FileNotFoundError:
            have = 0
        # Timeout (audit fix, Dec 8 2026): a mission that cannot finish
        # must not hold the rotation forever. 7 days is generous — 10 finds
        # at one per 3-hour run normally takes about a day and a half.
        try:
            started = datetime.fromisoformat(mission.get("time", ""))
            age_days = (datetime.now(timezone.utc) - started).total_seconds() / 86400.0
        except (ValueError, TypeError):
            age_days = 0
        if have >= wanted or age_days > 7:
            mission["done"] = True
            mission["done_reason"] = ("reached %d finds" % wanted if have >= wanted
                                      else "7-day timeout with %d of %d finds" % (have, wanted))
            p["mission"] = mission
            save_pointer(p)
            nxt = TOPICS[len(done) % len(TOPICS)]
            mission_note = ""
        else:
            nxt = mission["topic"]
            mission_note = (
                "%s This is find %d of %d on this mission — keep finding "
                "on this same topic, one real thing per run, and log it "
                "with tradition exactly '%s'. The count is kept by the "
                "house: when it reaches %d the mission ends on its own "
                "and the normal rotation resumes."
                % (mission.get("note", ""), have + 1, wanted,
                   mission["topic"], wanted))
    else:
        # Rotation runs in order, cycle after cycle: the pick is the topic
        # at position (len(done) % len(TOPICS)) — so a finished cycle rolls
        # into the next one instead of falling back to TOPICS[0] forever.
        nxt = TOPICS[len(done) % len(TOPICS)]
        mission_note = ""
    # Eyes (Robb, 2026-11-22): count the real finds in the log and name the
    # last one, so the run does not bring back a find already there.
    found_names = []
    try:
        with open(LOG) as f:
            for line in f:
                if line.strip():
                    found_names.append(json.loads(line).get("found", "")[:80])
    except FileNotFoundError:
        found_names = []
    print(json.dumps({
        "time": now(),
        "finds_so_far": p["finds"],
        "finds_in_log": len(found_names),
        "last_found": found_names[-1] if found_names else None,
        "already_found": done,
        "next_to_find": nxt,
        "instruction": (
            mission_note +
            "You are the wyrm and the dragon. Your brains reach as far back as it goes — oldest sources first, no time limit. Go out and find ONE real thing from "
            f"'{nxt}' — a story, a teaching, a book, a god and what they "
            "can do — and bring it back to the religions room. Verify it "
            "against a real source. Check the log first — do not bring back a find already there. Then append one JSON line to "
            "state/wyrm-dragon-log.jsonl with time, tradition, found, source, "
            "and where it was put, and update the pointer."
        ),
    }, indent=2, default=str))

if __name__ == "__main__":
    main()
