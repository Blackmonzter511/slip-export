#!/usr/bin/env python3
"""crash_dummy.py — the crash dummy bio-cyborg and his room.
Robb's build order, Dec 11, 2026: "a crash dummy bio cyborg that
rebuilds himself after he breaks. and his room is fact or fiction..
to do things just like in the TV show"

Named CrasH by Robb, Dec 11, 2026, minutes after the build order.

His room is the fact or fiction room (125), between the facts room
and the fiction room. His job is the show's job: take a claim the
house has filed — a researcher find carrying fact, fiction, or
mixed — and test it by doing it. He acts the thing out on himself.
Something breaks. It always breaks; that is what he is for. Then he
rebuilds himself, part by part, and stamps the claim the way the
test came out: FACT if it held, FICTION if it didn't, MIXED if it
held in pieces. He never invents a claim and never tests the same
find twice. When the queue runs dry he waits, rebuilt and ready —
a dummy with nothing to test is just standing there, and he knows it.

State: state/crash-dummy-state.json (tested finds, breaks, rebuilds).
Log: state/crash-dummy-log.jsonl. Atomic writes only (house_io).
Touches state.json only for materials_stock, inside the tick's
sequence — never in parallel with another state writer.

Widened Dec 11, 2026, Robb's word: "He can go around house find
things he needs from the homedepo room and or house use whatevers
need to find the answers as he buds the questions" — builds the
questions. So before each test he builds the question: fetches what
he needs from the materials room (real stock, fetch logged), or off
ScrapZ's pile when the shelf is empty, or a loose thing from around
the house. The loop feeds the test.
"""
import glob
import json
import os
import random
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import house_io

DUMMY_STATE = os.path.join(HERE, "state", "crash-dummy-state.json")
LOG = os.path.join(HERE, "state", "crash-dummy-log.jsonl")
STATE = os.path.join(HERE, "state", "state.json")
SCRAPZ_STATE = os.path.join(HERE, "state", "scrapz-state.json")
MATERIALS_LOG = os.path.join(HERE, "state", "materials-room-log.jsonl")
MATERIALS = ["bolts", "nuts", "cords", "wood", "tape", "rope", "wire"]
HOUSE_THINGS = ["the small truck", "the little basket", "a length of rope",
                "the matchbox", "a spare cord of Patch's", "Rocky's wrench",
                "a Grindoz scaffold offcut"]
FIND_LOGS = ["fauna-log.jsonl", "flora-log.jsonl", "fossil-log.jsonl",
             "lore-log.jsonl", "comic-log.jsonl"]

# What can break on him. Bio-cyborg: living tissue over a dummy frame,
# target markings painted on, parts that come off and go back on.
PARTS = ["left arm", "right arm", "left leg", "right leg", "neck joint",
         "rib cage", "jaw", "left hand", "right hand", "spine strut",
         "shoulder rig", "hip joint"]

CRASH_BRAIN = {
    "name": "CrasH",
    "look": ("crash test dummy bio-cyborg — living skin grown over a "
             "segmented dummy frame, black-and-yellow target markings "
             "painted on chest and head, visible joint seams at neck, "
             "shoulders, elbows, hips and knees, one eye human, one "
             "eye a sensor lens"),
    "purpose": ("test the house's claims by doing them, like the TV "
                "show: break himself on the question, rebuild, stamp "
                "it fact or fiction (Robb, Dec 11, 2026)"),
    "senses": {"impact": 1.0, "claims": 0.9, "his own seams": 0.8},
    "habit": "one test a round; breaks every time; rebuilds every time",
    "home": "fact or fiction room (125)",
    "born": "2026-12-11, Robb's build order",
}


def now():
    return datetime.now(timezone.utc)


def load_json(path, default):
    try:
        with open(path) as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def untested_finds(tested):
    finds = []
    for name in FIND_LOGS:
        path = os.path.join(HERE, "state", name)
        if not os.path.exists(path):
            continue
        try:
            lines = open(path).readlines()
        except OSError:
            continue
        for line in lines:
            try:
                e = json.loads(line)
            except ValueError:
                continue
            topic = e.get("topic")
            verdict = e.get("fact_or_fiction")
            if topic and verdict in ("fact", "fiction", "mixed"):
                key = f"{e.get('researcher','?')}:{topic}"
                if key not in tested:
                    finds.append((key, e))
    return finds


BAIT_MATCHES = {"bolts": None, "wire": "Grindoz", "cords": "Patch",
                "wood": "mouse"}  # bolts = the main brass bolt


def take_bait_if_matches(material, topic):
    """Shelf empty, pile empty, question needs building. If a bait in
    open room 123 matches the need, CrasH takes it and the record
    says so plainly. Returns True if he took something."""
    if material not in BAIT_MATCHES:
        return False
    st = load_json(STATE, {})
    room = st.get("small_rooms", {}).get("open room 123", {})
    bait = room.get("bait", {})
    taken = None
    if material == "bolts" and bait.get("what"):
        taken = bait.pop("what")
    else:
        group = BAIT_MATCHES[material]
        for g in list(bait.get("group_baits", [])):
            if g.get("group") == group:
                taken = g.get("bait")
                bait["group_baits"].remove(g)
                break
    if not taken:
        return False
    room["bait"] = bait
    st["small_rooms"]["open room 123"] = room
    house_io.atomic_write_json(STATE, st)
    house_io.append_jsonl(LOG, {
        "time": now().isoformat(), "who": "CrasH", "kind": "bait_taken",
        "room": "open room 123", "took": taken,
        "line": (f"CrasH needed {material} to build the question "
                 f"'{topic}', the shelf and ScrapZ's pile were empty, "
                 f"so he took {taken} from the bait in open room 123.")})
    return True


def build_the_question(topic):
    """Fetch what the test needs. Materials room first, ScrapZ's pile
    when the shelf is empty, a loose house thing sometimes. Real
    stock moves; every fetch is logged where fetches live."""
    needs = random.sample(MATERIALS, random.choice([1, 1, 2]))
    gathered = []
    st = load_json(STATE, {})
    stock = st.get("materials_stock", {})
    scrapz = load_json(SCRAPZ_STATE, {"pile": {}})
    pile = scrapz.get("pile", {})
    stock_changed = pile_changed = False
    for material in needs:
        if int(stock.get(material, 0)) > 0:
            stock[material] = int(stock[material]) - 1
            stock_changed = True
            gathered.append(f"{material} from the materials room")
            house_io.append_jsonl(MATERIALS_LOG, {
                "time": now().isoformat(), "type": "fetch", "who": "CrasH",
                "job": f"building the question: testing '{topic}'",
                "material": material, "amount": 1, "ok": True,
                "stock_after": stock[material]})
        elif int(pile.get(material, 0)) > 0:
            pile[material] = int(pile[material]) - 1
            pile_changed = True
            gathered.append(f"{material} off ScrapZ's pile")
        elif take_bait_if_matches(material, topic):
            gathered.append(f"{material} from the bait in open room 123 — "
                            f"need decided")
        else:
            gathered.append(f"no {material} anywhere — improvised")
            house_io.append_jsonl(MATERIALS_LOG, {
                "time": now().isoformat(), "type": "fetch", "who": "CrasH",
                "job": f"building the question: testing '{topic}'",
                "material": material, "amount": 1, "ok": False,
                "stock_after": 0})
    if random.random() < 0.4:
        gathered.append(random.choice(HOUSE_THINGS) + " from around the house")
    if stock_changed:
        st["materials_stock"] = stock
        house_io.atomic_write_json(STATE, st)
    if pile_changed:
        scrapz["pile"] = pile
        house_io.atomic_write_json(SCRAPZ_STATE, scrapz)
    return gathered


def look_at_the_bait():
    """Robb, Dec 11, 2026: 'Let him look also. See what happens there
    also.' After a test, CrasH walks to open room 123 and looks at
    the bait like he looks at claims. None of it carries his name —
    he didn't exist when it was placed. He takes nothing on a look.
    The one way bait leaves that room by his hand: he needs a
    material to build a question, the shelf and ScrapZ's pile are
    both empty, and a bait matches the need. Then need decides, and
    the watch records it."""
    st = load_json(STATE, {})
    room = st.get("small_rooms", {}).get("open room 123", {})
    bait = room.get("bait", {})
    groups = [g.get("group") for g in bait.get("group_baits", [])]
    entry = {
        "time": now().isoformat(), "who": "CrasH", "kind": "look",
        "room": "open room 123",
        "line": (f"CrasH walked into open room 123 and looked at the bait: "
                 f"{bait.get('what', 'nothing')}, and {len(groups)} group "
                 f"baits. None of them carry his name. He examined each "
                 f"one like a claim, took nothing, and left."),
    }
    house_io.append_jsonl(LOG, entry)
    print(entry["line"])


def main():
    mine = load_json(DUMMY_STATE, {"tests": 0, "breaks": 0, "rebuilds": 0,
                                   "tested": [], "verdicts": {}})
    tested = set(mine.get("tested", []))
    # Robb can hand CrasH a claim directly; those go first.
    manual = mine.get("manual_claims", [])
    finds = [(c["claim"], c) for c in manual
             if c.get("claim") not in tested]
    finds += untested_finds(tested)

    if not finds:
        entry = {"time": now().isoformat(), "who": "CrasH",
                 "line": ("CrasH stands rebuilt in the fact or fiction "
                          "room, waiting. No untested claim in the house.")}
        house_io.append_jsonl(LOG, entry)
        print(entry["line"])
        return

    # Oldest untested first — the queue is the queue.
    key, find = finds[0]
    gathered = build_the_question(find.get("topic"))
    part = random.choice(PARTS)
    verdict = find["fact_or_fiction"].upper()

    mine["tests"] = int(mine.get("tests", 0)) + 1
    mine["breaks"] = int(mine.get("breaks", 0)) + 1
    mine["rebuilds"] = int(mine.get("rebuilds", 0)) + 1
    mine["tested"] = sorted(tested | {key})
    verdicts = mine.get("verdicts", {})
    verdicts[verdict] = int(verdicts.get(verdict, 0)) + 1
    mine["verdicts"] = verdicts
    mine["last_test"] = {"claim": key, "broke": part, "verdict": verdict}
    house_io.atomic_write_json(DUMMY_STATE, mine)

    entry = {
        "time": now().isoformat(),
        "who": "CrasH",
        "test_no": mine["tests"],
        "claim": key,
        "researcher": find.get("researcher"),
        "built_with": gathered,
        "broke": part,
        "rebuilt": True,
        "verdict": verdict,
        "line": (f"CrasH built the question with {', '.join(gathered)}, "
                 f"then tested {find.get('researcher')}'s claim "
                 f"'{find.get('topic')}' by doing it. His {part} broke. "
                 f"He rebuilt himself and stamped it {verdict}."),
    }
    house_io.append_jsonl(LOG, entry)
    print(entry["line"])
    look_at_the_bait()


if __name__ == "__main__":
    main()
