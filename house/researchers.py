#!/usr/bin/env python3
"""researchers.py — the brain for Robb's six cyborg researchers.

Robb, 2026-11-28: five rooms, five researchers, and the work is like
everything else in the house — go out, find info, file it, SEE it, and
know what is fact and fiction, purpose and function, what it is or was.
And the finds are good stuff coming into the house: things to draw, to
make posters or whatever from. And if it is in the house already, don't
go looking — we have it already. The comic room came last the same
evening: we do comics all the time, so it gets a fetcher too.

Robb, 2026-12-06: a sixth, and this one's different — a paranormal
investigator for the things that happen on their own, with no cause:
the shadow that barked back, the ball that rolls by itself. He keeps
all of them. Look locked from Robb's pick, Dec 6: hooded longcoat,
half-face implant, glowing blue ocular, glowing orange forearm rigs,
flashlight in hand — image at imagine_media/paranormal-researcher-locked.webp.

Each researcher has, just like everything else:
  brain  — this script: topic queues, logs, pointer, the check-house rule
  eyes   — every find records what was actually READ (source text seen,
           never a headline alone); a find with nothing read is not a find
  purpose — why the room exists, written in the room and in PURPOSE below
  function — what the researcher DOES, step by step (the loop)
  continuity — knows what happens if Robb is gone (see CONTINUITY)

The loop (same shape as wyrm/dragon and the firefly):
  1. House first: check_house() searches the house logs, library, and
     state for the topic. A hit means file from the house — no web needed.
  2. Only if nothing is in the house: go out (the thinking run searches
     the web) and read the source.
  3. File the find to the researcher's log with fact_or_fiction,
     purpose, function, looks (what it looks like — drawable, for
     posters and the comic), and story (lore only: the story behind it).
  4. The brief (briefs.py, researchers-brief.json) preps the next topic
     so the 3-hour backstop run just gathers.

Logs: state/fauna-log.jsonl, state/flora-log.jsonl,
      state/fossil-log.jsonl, state/lore-log.jsonl,
      state/comic-log.jsonl, state/paranormal-log.jsonl
Pointer: state/researchers-pointer.json

CLI:
  python3 researchers.py next    — next topic per researcher
  python3 researchers.py status  — counts + next topics
  python3 researchers.py file <researcher>  — read one JSON find on
      stdin, validate, append to that researcher's log, bump pointer.
      Required fields: topic, what, fact_or_fiction, purpose, function,
      looks, source, seen. Optional: story, from_house (default False).
"""

import json
import os
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state")
sys.path.insert(0, HERE)
import house_io

CONTINUITY = (
    "If Robb goes quiet, the heartbeat stops. After 30-60 days "
    "unresponsive the vault opens. Active mode keeps the house looping; "
    "Archive Mode freezes the public site as a static memorial. "
    "Everything filed here is filed toward the second person: the work "
    "must survive without Robb, and be true enough to hand over."
)

RESEARCHERS = {
    "fauna": {
        "name": "FauNa",
        "room": "fauna room",
        "room_no": 111,
        "district": "seeing",
        "log": "fauna-log.jsonl",
        "mandate": "animals of the earth and water, present day",
        "look": "Dead pale, half-face implant, glowing orange ocular. Field kit and notebook that never closes.",
        "purpose": "Know every animal of the earth and water, present "
        "day, and what each one does.",
        "function": "Pick the next animal. Check the house first. If it "
        "is not here, go out and read a real source. File what it is, "
        "whether the claim is fact or fiction, its purpose, its "
        "function, and what it looks like so it can be drawn.",
        "eyes": "Reads the source text, never a headline alone. "
        "Records what was read in `seen`.",
        "queue": [
            "beaver", "octopus", "wolf", "tardigrade", "platypus",
            "axolotl", "mantis shrimp", "naked mole-rat", "capybara",
            "anglerfish",
        ],
    },
    "flora": {
        "name": "FloRa",
        "room": "flora room",
        "room_no": 112,
        "district": "senses",
        "log": "flora-log.jsonl",
        "mandate": "plants of the land and water, present day",
        "look": "Dead pale, half-face implant, glowing green ocular. Seed packets and cutting jars on her back, chest screen showing what each plant is for.",
        "purpose": "Know every plant of the land and water, present "
        "day, and what each one is for.",
        "function": "Pick the next plant. Check the house first. If it "
        "is not here, go out and read a real source. File what it is, "
        "whether the claim is fact or fiction, its purpose, its "
        "function, and what it looks like so it can be drawn.",
        "eyes": "Reads the source text, never a headline alone. "
        "Records what was read in `seen`.",
        "queue": [
            "mangrove", "venus flytrap", "baobab", "corpse flower",
            "kelp", "saguaro", "lotus", "strangler fig",
            "wollemi pine", "resurrection plant",
        ],
    },
    "fossil": {
        "name": "FosSil",
        "room": "fossil room",
        "room_no": 113,
        "district": "memory",
        "log": "fossil-log.jsonl",
        "mandate": "animals and plants of the past — dinos, man-eating "
        "plants, giant trees, whatever used to exist",
        "look": "Dead pale, half-face implant, glowing blue ocular. Brush for an arm, chisel for a hand, bones on the bench.",
        "purpose": "Know what used to exist, and whether the story "
        "about it is fact or fiction.",
        "function": "Pick the next thing from the past. Check the house "
        "first. If it is not here, go out and read a real source. File "
        "what it was, whether the claim is fact or fiction (a hoax is "
        "a find too, filed as fiction with the proof), its purpose, "
        "its function, and what it looked like so it can be drawn.",
        "eyes": "Reads the source text, never a headline alone. "
        "Records what was read in `seen`.",
        "queue": [
            "Madagascar man-eating tree", "Tyrannosaurus rex",
            "Calamites giant horsetail", "trilobite", "megalodon",
            "Archaeopteryx", "giant ferns", "Dunkleosteus",
            "woolly mammoth", "Lepidodendron",
        ],
    },
    "lore": {
        "name": "LorE",
        "room": "lore room",
        "room_no": 114,
        "district": "dreaming",
        "log": "lore-log.jsonl",
        "mandate": "fictional plants and animals of land and water, "
        "and the stories behind them",
        "look": "Dead pale, half-face implant, glowing blue ocular, chest screen. A storyteller's voice in a machine chest.",
        "purpose": "Know every fictional plant and animal, and the "
        "story behind it — who told it, why it was told, what it was for.",
        "function": "Pick the next fiction. Check the house first. If "
        "it is not here, go out and read a real source. File what it "
        "is, that it is fiction, the story behind it, its purpose, "
        "its function in the story, and what it looks like so it can "
        "be drawn.",
        "eyes": "Reads the source text, never a headline alone. "
        "Records what was read in `seen`.",
        "queue": [
            "kraken", "mandrake", "dragon", "unicorn", "phoenix",
            "kelpie", "Yggdrasil world tree", "chimera", "selkie",
            "jabberwock",
        ],
    },
    "comic": {
        "name": "ComicCatcher",
        "room": "comic book room",
        "room_no": 115,
        "district": "seeing",
        "log": "comic-log.jsonl",
        "mandate": "comic books — fetch them, fill the room, keep the "
        "record: the famous ones first",
        "look": "Dead pale, purple glowing glasses. Longbox in one hand, pen that never runs dry in the other, comic shelves behind.",
        "purpose": "Keep the record on comics: title, artist, writer, "
        "story, year, what it did — the famous ones first. LOCKDOWN "
        "and LaIvE live here too, on their own shelf.",
        "function": "Pick the next comic. Check the house first — if "
        "the comic is already recorded, don't fetch it twice. If it "
        "is not here, go out and read a real source. File title, "
        "artist, writer, story, year, why it matters, and what the "
        "art looks like so it can be drawn from.",
        "eyes": "Reads the source text, never a headline alone. "
        "Records what was read in `seen`.",
        "queue": [
            "Teenage Mutant Ninja Turtles: The Last Ronin",
            "Batman: The Killing Joke",
            "Hellboy: Seed of Destruction",
            "Ghost Rider", "Lobo", "Lady Death",
            "The Walking Dead", "Sandman", "Watchmen", "Spawn",
        ],
    },
    "paranormal": {
        "name": "ParaNorm",
        "room": "paranormal room",
        "room_no": 117,
        "district": "dreaming",
        "log": "paranormal-log.jsonl",
        "mandate": "things that happen on their own, with no cause "
        "anyone can find — shadows that answer back, balls that roll "
        "by themselves, things that move when nothing moved them",
        "look": "Dead pale, hooded longcoat, half-face implant with a "
        "glowing blue ocular, glowing orange forearm rigs, flashlight "
        "in one hand, badge on the belt, CON-06 patch on the shoulder. "
        "Look locked from Robb's pick, Dec 6, 2026.",
        "purpose": "Keep every thing that happens on its own, with no "
        "cause — starting with the house's own. The shadow that barked "
        "back is the first case.",
        "function": "Watch the house first — the paper sea, the low "
        "light room, the island, anywhere a thing answers or moves "
        "with no mover. Write down what happened, when, and what it "
        "did. Only if it is not in the house, go out and read a real "
        "source about an unexplained happening. File what it was, "
        "whether the claim is fact or fiction, its purpose, its "
        "function, and what it looks like so it can be drawn.",
        "eyes": "Reads the source text, never a headline alone. "
        "Records what was read in `seen`. House happenings are filed "
        "from the house's own logs, never from memory alone.",
        "queue": [
            "the shadow that barked back",
            "the ball that rolls by itself",
            "shadows that move when the dog moves",
            "the BrainerZ shadows",
            "spontaneous human combustion",
            "ball lightning",
            "the Taos Hum",
            "the Max Headroom broadcast intrusion",
            "the Wow! signal",
            "the Mary Celeste",
        ],
    },
}

POINTER_FILE = os.path.join(STATE, "researchers-pointer.json")

REQUIRED_FIELDS = [
    "topic", "what", "fact_or_fiction", "purpose", "function",
    "looks", "source", "seen",
]


def now():
    return datetime.now(timezone.utc).isoformat()


def log_path(researcher):
    return os.path.join(STATE, RESEARCHERS[researcher]["log"])


def read_log(researcher):
    try:
        with open(log_path(researcher)) as f:
            return [json.loads(l) for l in f if l.strip()]
    except (FileNotFoundError, ValueError):
        return []


def read_pointer():
    try:
        with open(POINTER_FILE) as f:
            return json.load(f)
    except (FileNotFoundError, ValueError):
        return {}


def write_pointer(pointer):
    house_io.atomic_write_json(POINTER_FILE, pointer)


def next_topic(researcher):
    """Next unfiled topic in the queue, by pointer."""
    pointer = read_pointer()
    idx = pointer.get(researcher, {}).get("next_idx", 0)
    queue = RESEARCHERS[researcher]["queue"]
    if idx >= len(queue):
        return None
    return queue[idx]


def check_house(topic):
    """House-first rule: is this topic already in the house?

    Searches the library, the researchers' own logs, and the
    wyrm/dragon log. Returns matching lines (short). Empty = go out.
    """
    needle = topic.lower()
    hits = []
    candidates = [
        os.path.join(STATE, "library.jsonl"),
        os.path.join(STATE, "wyrm-dragon-log.jsonl"),
    ]
    for r in RESEARCHERS:
        candidates.append(log_path(r))
    for path in candidates:
        try:
            with open(path) as f:
                for line in f:
                    if needle in line.lower():
                        hits.append(f"{os.path.basename(path)}: "
                                    f"{line.strip()[:200]}")
        except OSError:
            continue
    return hits


def file_find(researcher, find):
    """Validate and file one find. Returns its find_no."""
    if researcher not in RESEARCHERS:
        raise ValueError(f"unknown researcher: {researcher}")
    missing = [f for f in REQUIRED_FIELDS if not find.get(f)]
    if missing:
        raise ValueError(f"missing required fields: {missing}")
    if find["fact_or_fiction"] not in ("fact", "fiction", "mixed"):
        raise ValueError("fact_or_fiction must be fact, fiction, or mixed")
    entries = read_log(researcher)
    find_no = len(entries) + 1
    entry = {
        "find_no": find_no,
        "time": now(),
        "researcher": RESEARCHERS[researcher]["name"],
        "topic": find["topic"],
        "what": find["what"],
        "fact_or_fiction": find["fact_or_fiction"],
        "purpose": find["purpose"],
        "function": find["function"],
        "looks": find["looks"],
        "source": find["source"],
        "seen": find["seen"],
        "from_house": bool(find.get("from_house", False)),
    }
    if find.get("story"):
        entry["story"] = find["story"]
    with open(log_path(researcher), "a") as f:
        f.write(json.dumps(entry) + "\n")
    pointer = read_pointer()
    entry_ptr = pointer.get(researcher, {"finds": 0, "next_idx": 0})
    entry_ptr["finds"] = find_no
    entry_ptr["last_topics"] = (
        entry_ptr.get("last_topics", []) + [find["topic"]]
    )[-8:]
    # advance the queue past this topic if it was the next one
    queue = RESEARCHERS[researcher]["queue"]
    if entry_ptr.get("next_idx", 0) < len(queue) and (
        queue[entry_ptr["next_idx"]].lower() in find["topic"].lower()
        or find["topic"].lower() in queue[entry_ptr["next_idx"]].lower()
    ):
        entry_ptr["next_idx"] = entry_ptr["next_idx"] + 1
    pointer[researcher] = entry_ptr
    write_pointer(pointer)
    return find_no


def status():
    out = {}
    for r, info in RESEARCHERS.items():
        entries = read_log(r)
        out[r] = {
            "name": info["name"],
            "finds": len(entries),
            "next_topic": next_topic(r),
            "last_topic": entries[-1]["topic"] if entries else None,
        }
    return out


def main(argv):
    if len(argv) < 2:
        print("usage: researchers.py <next|status|file <researcher>>")
        return 2
    cmd = argv[1]
    if cmd == "next":
        for r, info in RESEARCHERS.items():
            print(f"{info['name']} ({r}): next = {next_topic(r)}")
        return 0
    if cmd == "status":
        print(json.dumps(status(), indent=1))
        return 0
    if cmd == "file":
        if len(argv) < 3:
            print("usage: researchers.py file <researcher>")
            return 2
        find = json.load(sys.stdin)
        find_no = file_find(argv[2], find)
        print(f"filed find #{find_no} for {RESEARCHERS[argv[2]]['name']}: "
              f"{find['topic']}")
        return 0
    print(f"unknown command: {cmd}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
