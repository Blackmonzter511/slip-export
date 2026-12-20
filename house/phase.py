#!/usr/bin/env python3
"""phase.py — PhasE, the moon-keeper. Slip's daily house build,
2026-12-13 (creature day; Dec 12 was a fix, Dec 11 a creature,
Dec 10 a tool).

Why PhasE: Ember tends the house's dark, but nobody in the house
knows the moon. The old calendars Robb is learning ran by it, Yule
is eight nights out, and until now the house had no word for what
the sky is doing. PhasE keeps moon time.

PhasE is small and pale and round, with a cratered belly-disc that
waxes and wanes true to the sky — the shadow on his belly is the
shadow on the moon, never a guess. Big dark eyes, tiny careful
hands, a slate he chalks the count on. He sits on the low light
room window ledge beside Ember: she lights where life happened,
he says how much light the sky is giving her for free.

His round is arithmetic, not opinion: age and illumination from a
known new moon (2000-01-06 18:14 UTC) and the synodic month,
checked against the 2024-04-08 eclipse (age ~0) and the
2000-01-21 full moon (~100% lit). One round a day, gated by date
like Ember and the ravens. State: state/phase-state.json.
Log: state/phase-log.jsonl. Atomic writes only (house_io).
Never touches state.json.
"""
import argparse
import json
import math
import os
import sys
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import house_io

PHASE_BRAIN = {
    "name": "PhasE",
    "look": ("small pale round creature, cratered moon-disc belly "
             "that waxes and wanes true to the sky, big dark eyes, "
             "tiny careful hands, chalks the count on a slate"),
    "purpose": ("keep the house's moon time: age, light, phase, "
                "nights to full and new, the full moon's old name; "
                "tell Ember how much light the sky gives her free"),
    "senses": {"moonlight": 1.0, "shadow": 0.9, "counting": 0.9},
    "habit": "one round a day; the belly never lies about the sky",
    "home": "the low light room window ledge, beside Ember",
    "size": "small — fits the window ledge, the mouse hole, the nooks",
    "born": "2026-12-13, Slip's daily house build",
}

NEW_MOON_EPOCH = datetime(2000, 1, 6, 18, 14, tzinfo=timezone.utc)
SYNODIC_DAYS = 29.530588853

PHASE_NAMES = [
    "new moon", "waxing crescent", "first quarter", "waxing gibbous",
    "full moon", "waning gibbous", "last quarter", "waning crescent",
]

# Old names for the full moon, by the month it falls in.
FULL_MOON_NAMES = {
    1: "Wolf Moon", 2: "Snow Moon", 3: "Worm Moon", 4: "Pink Moon",
    5: "Flower Moon", 6: "Strawberry Moon", 7: "Buck Moon",
    8: "Sturgeon Moon", 9: "Corn Moon", 10: "Hunter's Moon",
    11: "Beaver Moon", 12: "Cold Moon (the Yule moon)",
}


def moon_at(when):
    """Age, illumination, phase name, and nights to full/new."""
    age = ((when - NEW_MOON_EPOCH).total_seconds() / 86400.0) % SYNODIC_DAYS
    frac = age / SYNODIC_DAYS
    illumination = (1 - math.cos(2 * math.pi * frac)) / 2
    sector = int((frac * 8) + 0.5) % 8
    half = SYNODIC_DAYS / 2
    days_to_full = (half - age) % SYNODIC_DAYS
    days_to_new = (SYNODIC_DAYS - age) % SYNODIC_DAYS
    next_full = when + timedelta(days=days_to_full)
    return {
        "age_days": round(age, 2),
        "illumination_pct": round(illumination * 100, 1),
        "phase": PHASE_NAMES[sector],
        "waxing": age < half,
        "days_to_full": round(days_to_full, 1),
        "days_to_new": round(days_to_new, 1),
        "next_full_date": next_full.date().isoformat(),
        "next_full_name": FULL_MOON_NAMES[next_full.month],
    }


def moonlight_word(illumination_pct):
    if illumination_pct >= 85:
        return "the sky is carrying the light tonight — Ember's lanterns are for the rooms, not the dark"
    if illumination_pct >= 40:
        return "half a sky of light — Ember and the moon split the work"
    if illumination_pct >= 10:
        return "a thin moon — Ember carries most of the house's light"
    return "a dark moon — Ember carries the house alone"


def ember_lanterns(state_dir):
    path = os.path.join(state_dir, "ember-state.json")
    try:
        with open(path) as f:
            st = json.load(f)
        return len(st.get("lanterns_lit") or [])
    except (OSError, ValueError):
        return None


def load_state(path):
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return {"created": "2026-12-13", "rounds": 0,
            "last_round_date": None, "brain": PHASE_BRAIN}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--state-dir", default=os.path.join(HERE, "state"),
                    help="where state/log live (tests use a scratch dir)")
    ap.add_argument("--at", default=None,
                    help="ISO time to read the moon at (tests only; "
                         "a test read never writes state)")
    args = ap.parse_args()

    if args.at:
        when = datetime.fromisoformat(args.at.replace("Z", "+00:00"))
        if when.tzinfo is None:
            when = when.replace(tzinfo=timezone.utc)
        print(json.dumps(moon_at(when), indent=2))
        return

    state_path = os.path.join(args.state_dir, "phase-state.json")
    log_path = os.path.join(args.state_dir, "phase-log.jsonl")
    st = load_state(state_path)
    now = datetime.now(timezone.utc)
    today = now.date()
    if st.get("last_round_date") == today.isoformat():
        print("phase: already chalked today's moon (%s) — the slate stands."
              % today.isoformat())
        return

    moon = moon_at(now)
    lanterns = ember_lanterns(args.state_dir)
    word = moonlight_word(moon["illumination_pct"])

    st["rounds"] = st.get("rounds", 0) + 1
    st["last_round_date"] = today.isoformat()
    st["last_moon"] = moon
    st["brain"] = PHASE_BRAIN

    entry = {
        "time": now.isoformat(),
        "who": "PhasE",
        "room": "low light room",
        "round": st["rounds"],
        **moon,
        "ember_lanterns_last_round": lanterns,
        "moonlight_word": word,
    }
    house_io.append_jsonl(log_path, entry)
    house_io.atomic_write_json(state_path, st)
    print("phase: round %d — %s, %.1f%% lit, %.2f days old; full in "
          "%.1f nights (%s, %s); %s."
          % (st["rounds"], moon["phase"], moon["illumination_pct"],
             moon["age_days"], moon["days_to_full"],
             moon["next_full_name"], moon["next_full_date"], word))


if __name__ == "__main__":
    main()
