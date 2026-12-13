#!/usr/bin/env python3
"""ember.py — Ember, the lantern-tender. Slip's daily house build,
2026-12-11 (creature day; Dec 10 was a tool, Dec 9 a fix).

Why Ember: the house is heading into the darkest stretch of the year,
Yule on Dec 21, and nobody's job is the light. The matchbox sits in
the low light room as a loose thing, the war pets carry lanterns, the
fused boss carries one — but no one walks the house at dark and
notices where life actually happened that day, and where it didn't.

Ember is small and soot-black, about the size of a coal scuttle, with
a belly that glows like a banked coal and long careful fingers for
trimming wicks. She does not invent activity: her round reads the
house's own logs from the last 24 hours, and she lights one lantern
in each room the records name. Rooms lit on the last round that no
record names today have gone dark, and she says so. One lantern she
keeps burning in the low light room every night until Yule, and she
counts the nights left.

One round per day, gated by date like the ravens. State:
state/ember-state.json. Log: state/ember-log.jsonl. Atomic writes
only (house_io). Never touches state.json.
"""
import argparse
import collections
import glob
import json
import os
import sys
from datetime import date, datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import house_io

EMBER_BRAIN = {
    "name": "Ember",
    "look": ("small soot-black creature, coal-scuttle sized, belly "
             "glowing like a banked coal, long careful fingers, "
             "carries a tiny lantern and a wick trimmer"),
    "purpose": ("tend the house's light through the dark stretch: "
                "light a lantern where the day's records say life "
                "happened, name the rooms that went dark, keep one "
                "lantern burning in the low light room until Yule"),
    "senses": {"dark": 1.0, "warmth": 0.9, "stillness": 0.8},
    "habit": "one round a day; never lights a room on a guess",
    "home": "the low light room, by the matchbox (she tends it, "
            "she does not own it — it stays a loose thing)",
    "born": "2026-12-11, Slip's daily house build",
}


def now():
    return datetime.now(timezone.utc)


def short_room(name):
    for sep in (" — ", ": "):
        if sep in name:
            return name.split(sep)[0].strip()
    return name.strip()


def rooms_named_in_records(state_dir, hours=24):
    """Rooms the house's own logs name in the last `hours`, counted.
    Only entries carrying a 'room' field count — no guessing."""
    cutoff = now() - timedelta(hours=hours)
    counts = collections.Counter()
    for path in sorted(glob.glob(os.path.join(state_dir, "*-log.jsonl"))):
        if os.path.basename(path) == "ember-log.jsonl":
            continue  # her own round is not activity
        with open(path, errors="ignore") as f:
            for line in f:
                try:
                    entry = json.loads(line)
                except ValueError:
                    continue
                room = entry.get("room")
                if not room:
                    continue
                stamp = entry.get("time") or entry.get("at") or entry.get("date")
                try:
                    when = datetime.fromisoformat(
                        str(stamp).replace("Z", "+00:00"))
                except ValueError:
                    continue
                if when.tzinfo is None:
                    when = when.replace(tzinfo=timezone.utc)
                if when >= cutoff:
                    counts[short_room(str(room))] += 1
    return counts


def nights_to_yule(today):
    yule = date(today.year, 12, 21)
    if today > yule:
        yule = date(today.year + 1, 12, 21)
    return (yule - today).days


def load_state(path):
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return {"created": "2026-12-11", "rounds": 0, "last_round_date": None,
            "lanterns_lit": [], "yule_lantern_nights_kept": 0, "brain": EMBER_BRAIN}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--state-dir", default=os.path.join(HERE, "state"),
                    help="where state/log live (tests use a scratch dir)")
    args = ap.parse_args()
    state_path = os.path.join(args.state_dir, "ember-state.json")
    log_path = os.path.join(args.state_dir, "ember-log.jsonl")

    st = load_state(state_path)
    today = now().date()
    if st.get("last_round_date") == today.isoformat():
        print("ember: already made her round today (%s) — lanterns stand."
              % today.isoformat())
        return

    counts = rooms_named_in_records(args.state_dir)
    lit = sorted(counts)
    before = set(st.get("lanterns_lit") or [])
    went_dark = sorted(before - set(lit))
    newly_lit = sorted(set(lit) - before)
    nights = nights_to_yule(today)

    st["rounds"] = st.get("rounds", 0) + 1
    st["last_round_date"] = today.isoformat()
    st["lanterns_lit"] = lit
    st["yule_lantern_nights_kept"] = st.get("yule_lantern_nights_kept", 0) + 1
    st["brain"] = EMBER_BRAIN

    entry = {
        "time": now().isoformat(),
        "who": "Ember",
        "round": st["rounds"],
        "lanterns_lit": lit,
        "records_per_room": dict(sorted(counts.items())),
        "newly_lit": newly_lit,
        "went_dark": went_dark,
        "yule_lantern": "kept burning in the low light room",
        "nights_to_yule": nights,
    }
    house_io.append_jsonl(log_path, entry)
    house_io.atomic_write_json(state_path, st)
    print("ember: round %d — %d lanterns lit (%s); went dark: %s; "
          "%d nights to Yule, low light lantern kept."
          % (st["rounds"], len(lit), ", ".join(lit) or "none",
             ", ".join(went_dark) or "none", nights))


if __name__ == "__main__":
    main()
