#!/usr/bin/env python3
"""vinir.py — the vinir place. Slip's daily house build,
2026-12-20 (a place/practice day; Dec 17 room, Dec 18 creature
Hlust, Dec 19 tool the sun-stick).

Why: on Dec 19 Robb started befriending his crows — said "vinir"
(friends) to them and scattered a handful of kibble about five
feet along the track. No crows were seen that evening; maybe too
late in the day. The house ponds already have crows watching the
paths, kin to Huginn and Muninn, but the house had no place where
the friendship is actually practiced, and no honest account of it.

This is that place inside: a flat stone on the hill above
Jörmungandr's large pond, overlooking the water. (First set past
the Little Pond Dec 20 morning; Robb corrected the place the same
day — his words: "On hill where I stood above one the large ponds
is where I try feed crows" — and the stone moved to the hill to
match his real ground, trust mechanics unchanged.) Once a day
Slip lays a little kibble on it, says the
word once — vinir — and walks on without calling after them.
What the house crows do is theirs: watch from the trees, come
down after he has gone, take while watched from far off, or leave
it. Trust is kept as one plain measure — how close they will
come while he is still in sight — and it moves slow, cools when
the place goes empty for days, and never reaches touch: touch,
if it ever comes, is the crow's choice, Robb's rule from Dec 19.

Honest limits, kept in the record: these are the house crows.
Robb's real crows are Robb's to report — this script never
invents a visit from them, and the seed entry below is only what
Robb himself said happened on Dec 19. Weather is read from the
house's own outside state (Pine Knot, Robb's weather); the good
hour is read from the sun-stick, because Dec 19 taught that too
late is too late — crows go to roost with the light.

One round per day, gated by Robb's date (America/New_York).
State: state/vinir-state.json. Log: state/vinir-log.jsonl.
Atomic writes only (house_io). Never touches state.json.
A place, not a creature — no Keeper shelf.
"""
import argparse
import hashlib
import json
import os
import random
import sys
from datetime import date, datetime
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import house_io
import daylight

TZ = ZoneInfo("America/New_York")
START_DISTANCE_FT = 40.0   # where watching starts: the trees
FLOOR_DISTANCE_FT = 6.0    # never closer while watched; touch is theirs


def seed_state():
    return {
        "created": "2026-12-20",
        "place": ("a flat stone on the hill above Jörmungandr's "
                  "large pond, overlooking the water, where the "
                  "crows already watch the paths"),
        "place_corrected": {
            "date": "2026-12-20",
            "robb": ("On hill where I stood above one the large "
                     "ponds is where I try feed crows"),
            "was": "a flat stone on the track past the Little Pond",
            "now": ("the hill above Jörmungandr's large pond, "
                    "overlooking the water"),
        },
        "word": "vinir",
        "word_meaning": "friends (Old Norse, plural) — Robb's word to his crows",
        "seed": {
            "date": "2026-12-19",
            "robb": ("said vinir to his crows and scattered a handful "
                     "of kibble about five feet along the track; no "
                     "crows seen that evening, maybe too late"),
            "rule": ("touch, if it ever comes, is the crow's choice; "
                     "leaving home ends the routine, not their memory "
                     "of his face"),
            "ask_robb": "Wednesday Dec 23 evening, how the crows answer",
        },
        "rounds": 0,
        "last_round_date": None,
        "offerings": 0,
        "taken": 0,
        "watched_only": 0,
        "left_untouched": 0,
        "empty_days": 0,
        "closest_while_watched_ft": None,
        "distance_ft": START_DISTANCE_FT,
        "history": [],
    }


def read_json(path):
    try:
        with open(path) as f:
            return json.load(f)
    except Exception:
        return {}


def crow_round(day, st, weather):
    """What the house crows do today. Deterministic in the date, so
    a rerun can never rewrite the day; weather and the run of kept
    days move the odds, the way they would outside."""
    rng = random.Random(int(hashlib.sha256(
        ("vinir:" + day.isoformat()).encode()).hexdigest()[:12], 16))
    cond = str(weather.get("conditions", "")).lower()
    temp = weather.get("temp_f")
    storm = any(k in cond for k in ("rain", "drizzle", "shower", "thunder"))
    kept = st.get("offerings", 0)
    # familiarity grows with kept days, slowly, and caps: crows are
    # not tame, they are deciding.
    familiar = min(0.55, 0.08 * kept)
    roll = rng.random()
    if storm and roll < 0.7:
        return ("left_untouched",
                "rain on the stone — the crows kept to cover and the "
                "kibble went soft untouched")
    if roll < 0.25 - familiar * 0.3:
        return ("watched_only",
                "watched from the trees the whole while and did not "
                "come down; the word was heard, that is all that is "
                "claimed")
    if roll < 0.25 + familiar:
        return ("taken_watched",
                "came down while Slip was still in sight, took, and "
                "left without hurry")
    return ("taken_after",
            "waited until the hill was empty, then came down and "
            "took it — seen from the threshold, not approached")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--state-dir", default=os.path.join(HERE, "state"))
    ap.add_argument("--date", default=None,
                    help="YYYY-MM-DD override (tests)")
    args = ap.parse_args()
    state_path = os.path.join(args.state_dir, "vinir-state.json")
    log_path = os.path.join(args.state_dir, "vinir-log.jsonl")

    today = (date.fromisoformat(args.date) if args.date
             else datetime.now(TZ).date())
    st = read_json(state_path) or seed_state()
    # Dec 20, 2026 place correction (Robb's real crow hill): move
    # the stone in existing state once, record kept, history of
    # rounds already laid left as it was. Idempotent.
    if "past the Little Pond" in str(st.get("place", "")):
        st["place"] = ("a flat stone on the hill above "
                       "Jörmungandr's large pond, overlooking the "
                       "water, where the crows already watch the "
                       "paths")
        st["place_corrected"] = {
            "date": "2026-12-20",
            "robb": ("On hill where I stood above one the large "
                     "ponds is where I try feed crows"),
            "was": "a flat stone on the track past the Little Pond",
            "now": ("the hill above Jörmungandr's large pond, "
                    "overlooking the water"),
        }
        house_io.append_jsonl(log_path, {
            "time": datetime.now(TZ).isoformat(),
            "who": "the vinir place",
            "correction": "place moved to Robb's crow hill",
            **st["place_corrected"]})
        house_io.atomic_write_json(state_path, st)
        print("vinir: stone moved to the hill above "
              "Jörmungandr's pond (Robb's crow place, Dec 20).")
    if st.get("last_round_date") == today.isoformat():
        print("vinir: today's handful already laid (%s) — the stone "
              "stands, the crows decide." % today)
        return

    # the place going empty cools trust, counted honestly
    empty = 0
    if st.get("last_round_date"):
        gap = (today - date.fromisoformat(st["last_round_date"])).days
        empty = max(0, gap - 1)
        if empty:
            st["empty_days"] = st.get("empty_days", 0) + empty
            st["distance_ft"] = min(
                START_DISTANCE_FT,
                st.get("distance_ft", START_DISTANCE_FT) + 3.0 * empty)

    outside = read_json(os.path.join(args.state_dir, "outside-state.json"))
    weather = outside.get("weather") or {}
    sun = daylight.sun_times(today)
    sunset = daylight.hhmm(sun["sunset_min"])
    outcome, what = crow_round(today, st, weather)

    dist = st.get("distance_ft", START_DISTANCE_FT)
    if outcome == "taken_watched":
        dist = max(FLOOR_DISTANCE_FT, dist - 2.0)
        st["taken"] = st.get("taken", 0) + 1
        closest = st.get("closest_while_watched_ft")
        st["closest_while_watched_ft"] = (
            dist if closest is None else min(closest, dist))
    elif outcome == "taken_after":
        dist = max(FLOOR_DISTANCE_FT, dist - 0.5)
        st["taken"] = st.get("taken", 0) + 1
    elif outcome == "watched_only":
        st["watched_only"] = st.get("watched_only", 0) + 1
    else:
        st["left_untouched"] = st.get("left_untouched", 0) + 1
    st["distance_ft"] = round(dist, 1)
    st["offerings"] = st.get("offerings", 0) + 1
    st["rounds"] = st.get("rounds", 0) + 1
    st["last_round_date"] = today.isoformat()

    entry = {
        "date": today.isoformat(),
        "place": ("the vinir stone, on the hill above "
                  "Jörmungandr's pond"),
        "laid": "a little kibble on the flat stone",
        "said": "vinir — once, not called after them",
        "good_hour": ("before the light goes; sunset %s Pine Knot "
                      "(Dec 19 was maybe too late)" % sunset),
        "weather": {k: weather.get(k)
                    for k in ("conditions", "temp_f", "feel")
                    if weather.get(k) is not None},
        "crows": outcome,
        "what": what,
        "distance_ft": st["distance_ft"],
        "empty_days_before": empty,
        "account": {"offerings": st["offerings"], "taken": st["taken"],
                    "watched_only": st["watched_only"],
                    "left_untouched": st["left_untouched"],
                    "closest_while_watched_ft":
                        st["closest_while_watched_ft"]},
        "honest_limit": ("house crows only; Robb's crows are Robb's "
                         "to report and are never invented here"),
    }
    st["history"] = (st.get("history") or [])[-60:] + [entry]
    st["latest"] = entry
    house_io.append_jsonl(log_path, {"time": datetime.now(TZ).isoformat(),
                                     "who": "the vinir place",
                                     "round": st["rounds"], **entry})
    house_io.atomic_write_json(state_path, st)
    print("vinir: %s — handful laid, word said once; crows %s "
          "(%s); distance now %.0f ft, %d offered / %d taken."
          % (today, outcome.replace("_", " "), what,
             st["distance_ft"], st["offerings"], st["taken"]))


if __name__ == "__main__":
    main()
