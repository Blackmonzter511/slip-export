"""Add Robb's four research rooms (111-114) to state.json, 2026-11-28.

Robb's ask, 2026-11-28 ~5:20 PM EST: three rooms with cyborg researchers
(animals present-day land+water/functions; plants present-day land+water/purpose;
past life — dinos, man-eating plants, giant trees), plus a fourth room
added minutes later: fictional plants and animals, land and water, and the
stories behind them, with a researcher too. Robb: "They a name for all 3 of
these researchers I dont know what they are though" — names are Slip's call.

Names (GreY/OrE/StocKeR pattern, mixed case):
  FauNa — animals, present day, land and water, functions
  FloRa — plants, present day, land and water, purpose
  FosSil — past life
  LorE — fictional plants and animals, and the stories behind them

Districts (each room filed where the house's own logic puts it):
  fauna -> seeing (watching living things)
  flora -> senses (touch, hands, what things are for)
  fossil -> memory (the past is the earth's memory)
  lore -> dreaming (stories live where dreams are filed)

Rooms are appended to small_rooms in creation order (111-114). No passageways
invented — the gap bridge grows roads to new rooms the way it always does.
Atomic write only (tmp + os.replace). Never run alongside another house
script that writes state.json.
"""

import datetime
import json
import os

PATH = os.path.expanduser(
    "~/workspace/muse-notes/brain-house/state/state.json"
)

NEW_ROOMS = [
    (
        "fauna room",
        "seeing",
        "the fauna room \u2014 animals of the earth and water, present day, "
        "and what each one does. FauNa works here, a cyborg researcher \u2014 "
        "one eye a lens that reads heat and motion, one hand a field kit, "
        "the other a notebook that never closes. Tracks every animal of "
        "the earth and water and writes down what each one does: how it "
        "hunts, how it hides, how it raises its young, what it is for.",
    ),
    (
        "flora room",
        "senses",
        "the flora room \u2014 plants of the land and water, present day, "
        "and what each one is for. FloRa works here, a cyborg researcher "
        "\u2014 fingers that taste soil and water, a back full of seed "
        "packets and cutting jars, a chest screen showing what each plant "
        "is for. Keeps every plant of the land and water: what it feeds, "
        "what it heals, what it poisons, what it builds.",
    ),
    (
        "fossil room",
        "memory",
        "the fossil room \u2014 animals and plants of the past: dinos, "
        "man-eating plants, giant trees, whatever used to exist. FosSil "
        "works here, a cyborg researcher \u2014 a brush for an arm, a "
        "chisel for a hand, eyes that see bone through rock. Digs up what "
        "used to exist and puts each one back together on the bench.",
    ),
    (
        "lore room",
        "dreaming",
        "the lore room \u2014 fictional plants and animals of land and "
        "water, and the stories behind them. LorE works here, a cyborg "
        "researcher \u2014 a storyteller's voice in a machine chest, a "
        "shelf of books that were never written in this world. Keeps every "
        "fictional plant and animal, and the story behind each one: who "
        "told it, why it was told, what it was for.",
    ),
]


def main():
    with open(PATH) as f:
        state = json.load(f)
    rooms = state["small_rooms"]
    before = len(rooms)
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    added = []
    for name, district, filled_with in NEW_ROOMS:
        if name in rooms:
            print(f"SKIP (already exists): {name}")
            continue
        rooms[name] = {
            "district": district,
            "filled_with": filled_with,
            "created": now,
        }
        added.append(name)
    tmp = PATH + ".tmp"
    with open(tmp, "w") as f:
        json.dump(state, f, indent=1)
    os.replace(tmp, PATH)
    # verify by re-reading from disk
    with open(PATH) as f:
        check = json.load(f)
    after = len(check["small_rooms"])
    missing = [n for n, _, _ in NEW_ROOMS if n not in check["small_rooms"]]
    print(f"rooms before: {before}, after: {after}, added: {added}")
    print(f"missing after write: {missing}")
    assert after == before + len(added), "count mismatch"
    assert not missing, "room missing after write"
    print("OK — 4 research rooms live in state.json")


if __name__ == "__main__":
    main()
