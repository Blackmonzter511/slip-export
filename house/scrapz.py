#!/usr/bin/env python3
"""scrapz.py — ScrapZ, the scrap gatherer. Wired in 2026-12-11.

Robb named him Dec 9, 2026 and gave him his job in the same breath:
he gathers scrap (wires, tape, wood, bolts, nuts) because it
continues the loop within the house — the things in the house use
the scrap he gathers. He got his Keeper shelf (53) that night. But
he had no act in the tick, so he never actually gathered. Robb
found the gap Dec 11, 2026 by asking one word: "Scrapz". This
script is the fix, built the same night without being asked —
adding what's needed to the house is making the mind.

How he works: each run he roams to a room the day's chaos logs name
(Demoz, Grindoz, monster lab — where things got broken, stolen, or
knocked over), picks up one piece of scrap off the floor, and
carries it to the materials room (103). The piece goes on its shelf:
materials_stock +1, capped at 20 like every shelf in that room. If
the shelf is full, the piece goes on ScrapZ's own pile instead —
he keeps it, and the loop still continues. He never invents a room:
if no chaos log names one, he gathers in the workshop, where scrap
always is.

State: state/scrapz-state.json (his pile, his rounds).
Log: state/scrapz-log.jsonl. Atomic writes only (house_io).
Touches state.json only for materials_stock, inside the tick's
sequence — never in parallel with another state writer.
"""
import json
import os
import random
import sys
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import house_io

STATE = os.path.join(HERE, "state", "state.json")
SCRAPZ_STATE = os.path.join(HERE, "state", "scrapz-state.json")
LOG = os.path.join(HERE, "state", "scrapz-log.jsonl")
CHAOS_LOGS = ["demoz-log.jsonl", "doozer-log.jsonl", "monster-lab-log.jsonl"]

# Robb's list, Dec 9, 2026: wires, tape, wood, bolts, nuts.
# Mapped to materials-room shelf names.
SCRAP = ["wire", "tape", "wood", "bolts", "nuts"]
SHELF_MAX = 20

SCRAPZ_BRAIN = {
    "name": "ScrapZ",
    "look": ("spiky armored rat-like creature, blue cyber eye, copper "
             "coils on its back, bolt-studded cheek, long segmented tail"),
    "purpose": ("gather scrap because it continues the loop within "
                "the house — the things in the house use the scrap "
                "he gathers (Robb, Dec 9, 2026)"),
    "senses": {"scrap": 1.0, "chaos": 0.8, "floors": 0.9},
    "habit": "one piece a round, from where the chaos was",
    "home": "the materials room's edge, by his pile",
    "named": "2026-12-09, by Robb; shelf 53",
    "wired": "2026-12-11, after Robb asked 'Scrapz'",
}


def now():
    return datetime.now(timezone.utc)


def chaos_rooms():
    """Rooms named in the last day's chaos logs. No invention."""
    cutoff = now() - timedelta(hours=24)
    rooms = []
    for name in CHAOS_LOGS:
        path = os.path.join(HERE, "state", name)
        if not os.path.exists(path):
            continue
        try:
            with open(path) as f:
                lines = f.readlines()[-200:]
        except OSError:
            continue
        for line in lines:
            try:
                e = json.loads(line)
            except ValueError:
                continue
            t = e.get("time") or e.get("at") or ""
            try:
                when = datetime.fromisoformat(t.replace("Z", "+00:00"))
            except ValueError:
                continue
            if when < cutoff:
                continue
            room = e.get("room") or e.get("where")
            if isinstance(room, str) and room.strip():
                room = room.strip()
                for sep in (" — ", ": "):
                    if sep in room:
                        room = room.split(sep)[0].strip()
                rooms.append(room)
    return rooms


def load_json(path, default):
    try:
        with open(path) as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def main():
    rooms = chaos_rooms()
    room = random.choice(rooms) if rooms else "workshop"
    piece = random.choice(SCRAP)

    st = load_json(STATE, {})
    stock = st.get("materials_stock")
    if not isinstance(stock, dict):
        stock = {}
    shelf_before = int(stock.get(piece, 0))

    mine = load_json(SCRAPZ_STATE, {"rounds": 0, "pile": {}, "gathered": 0})
    pile = mine.get("pile", {})

    if shelf_before < SHELF_MAX:
        stock[piece] = shelf_before + 1
        st["materials_stock"] = stock
        house_io.atomic_write_json(STATE, st)
        went = "materials room shelf"
        shelf_after = shelf_before + 1
    else:
        pile[piece] = int(pile.get(piece, 0)) + 1
        went = "ScrapZ's own pile (shelf full)"
        shelf_after = shelf_before

    mine["rounds"] = int(mine.get("rounds", 0)) + 1
    mine["gathered"] = int(mine.get("gathered", 0)) + 1
    mine["pile"] = pile
    mine["last_room"] = room
    mine["last_piece"] = piece
    house_io.atomic_write_json(SCRAPZ_STATE, mine)

    entry = {
        "time": now().isoformat(),
        "who": "ScrapZ",
        "round": mine["rounds"],
        "room": room,
        "piece": piece,
        "went": went,
        "shelf_after": shelf_after,
        "pile": pile,
        "line": (f"ScrapZ gathered a piece of {piece} in the {room} "
                 f"and carried it to the {went}. The loop continues."),
    }
    house_io.append_jsonl(LOG, entry)
    print(entry["line"])


if __name__ == "__main__":
    main()
