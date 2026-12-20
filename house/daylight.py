#!/usr/bin/env python3
"""daylight.py — the sun-stick. Slip's daily house build,
2026-12-19 (tool day; Dec 17 room, Dec 18 creature Hlust).

Why: Ember counts the nights to Yule and PhasE keeps the moon,
but nobody in the house measures the sun itself. Robb keeps two
Yule markers — Dec 21, 2026 solstice light and Jan 22, 2027
full-moon oath night — and practices same time, same weather.
The house could say how many nights were left and never say
whether the light was still shrinking or had started back.

This tool is a carved stick at the threshold, not a creature:
pure solar math (NOAA fractional-year equations, no network)
for Pine Knot, KY — Robb's weather place since Dec 16, the same
coordinates outside_cycle.py uses (36.662, -84.434). Each day it
cuts one notch: sunrise, sunset, solar noon, day length, light
gained or lost against yesterday and against the solstice day,
and the count to both Yule markers. Before the solstice it says
the light is still shrinking and by how much; after, it says
the light is returning and by how much. It invents nothing —
cloud and snow change what Robb sees, not where the sun stands,
and the stick says so.

One round per day, gated by Robb's date (America/New_York).
State: state/daylight-state.json. Log: state/daylight-log.jsonl.
Atomic writes only (house_io). Never touches state.json.
A tool, not a creature — no Keeper shelf.
"""
import argparse
import json
import math
import os
import sys
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import house_io

LAT = 36.662          # Pine Knot, KY — same as outside_cycle.py
LON = -84.434
TZ = ZoneInfo("America/New_York")
SOLSTICE = date(2026, 12, 21)   # Robb's first Yule marker
OATH_NIGHT = date(2027, 1, 22)  # Robb's second Yule marker


def sun_times(day):
    """Sunrise/sunset/solar-noon in local minutes past midnight,
    NOAA fractional-year approximation (accurate to ~a minute)."""
    doy = day.timetuple().tm_yday
    leap = 366 if (day.year % 4 == 0 and
                   (day.year % 100 != 0 or day.year % 400 == 0)) else 365
    gamma = 2 * math.pi / leap * (doy - 1)  # at local noon, approx
    eqtime = 229.18 * (0.000075 + 0.001868 * math.cos(gamma)
                       - 0.032077 * math.sin(gamma)
                       - 0.014615 * math.cos(2 * gamma)
                       - 0.040849 * math.sin(2 * gamma))  # minutes
    decl = (0.006918 - 0.399912 * math.cos(gamma)
            + 0.070257 * math.sin(gamma)
            - 0.006758 * math.cos(2 * gamma)
            + 0.000907 * math.sin(2 * gamma)
            - 0.002697 * math.cos(3 * gamma)
            + 0.00148 * math.sin(3 * gamma))  # radians
    lat = math.radians(LAT)
    cos_ha = (math.cos(math.radians(90.833)) / (math.cos(lat) * math.cos(decl))
              - math.tan(lat) * math.tan(decl))
    cos_ha = max(-1.0, min(1.0, cos_ha))
    ha = math.degrees(math.acos(cos_ha))  # degrees, positive
    # UTC offset for this date in Robb's timezone
    offset_h = datetime(day.year, day.month, day.day, 12,
                        tzinfo=TZ).utcoffset().total_seconds() / 3600
    noon = 720 - 4 * LON - eqtime + offset_h * 60
    sunrise = noon - ha * 4
    sunset = noon + ha * 4
    return {"sunrise_min": sunrise, "sunset_min": sunset,
            "solar_noon_min": noon, "day_length_min": sunset - sunrise}


def hhmm(minutes):
    m = int(round(minutes)) % (24 * 60)
    h, mm = divmod(m, 60)
    suffix = "AM" if h < 12 else "PM"
    return "%d:%02d %s" % (h % 12 or 12, mm, suffix)


def notch(day):
    t = sun_times(day)
    y = sun_times(day - timedelta(days=1))
    # the floor: shortest light in the solstice week (the turn
    # instant and the shortest day need not share a date)
    floor = min(sun_times(SOLSTICE + timedelta(days=i))["day_length_min"]
                for i in range(-3, 5))
    delta_y = t["day_length_min"] - y["day_length_min"]
    delta_s = t["day_length_min"] - floor
    if day < SOLSTICE:
        turning = ("light still shrinking — %.1f min less than "
                   "yesterday, %.1f min above the solstice floor"
                   % (-delta_y, delta_s))
    elif day == SOLSTICE:
        turning = "the solstice itself — the shortest light, the turn"
    elif delta_y < 0:
        turning = ("past the marker, light still settling to its "
                   "floor — %.1f min less than yesterday" % -delta_y)
    else:
        turning = ("light returning — %.1f min more than "
                   "yesterday, %.1f min above the solstice floor"
                   % (delta_y, delta_s))
    return {
        "date": day.isoformat(),
        "place": "Pine Knot, KY (Robb's weather, Dec 16, 2026)",
        "sunrise": hhmm(t["sunrise_min"]),
        "sunset": hhmm(t["sunset_min"]),
        "solar_noon": hhmm(t["solar_noon_min"]),
        "day_length_min": round(t["day_length_min"], 1),
        "day_length": "%dh %02dm" % divmod(int(round(t["day_length_min"])), 60),
        "change_vs_yesterday_min": round(delta_y, 2),
        "above_solstice_floor_min": round(delta_s, 2),
        "days_to_solstice": (SOLSTICE - day).days,
        "days_to_oath_night": (OATH_NIGHT - day).days,
        "turning": turning,
        "honest_limit": ("where the sun stands, not what the sky "
                         "shows — cloud and snow are outside_cycle's "
                         "to say"),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--state-dir", default=os.path.join(HERE, "state"))
    ap.add_argument("--date", default=None,
                    help="YYYY-MM-DD override (tests)")
    args = ap.parse_args()
    state_path = os.path.join(args.state_dir, "daylight-state.json")
    log_path = os.path.join(args.state_dir, "daylight-log.jsonl")

    today = (date.fromisoformat(args.date) if args.date
             else datetime.now(TZ).date())
    st = {"created": "2026-12-19", "rounds": 0,
          "last_round_date": None, "notches": []}
    if os.path.exists(state_path):
        with open(state_path) as f:
            st = json.load(f)
    if st.get("last_round_date") == today.isoformat():
        print("daylight: today's notch already cut (%s) — stick stands."
              % today)
        return

    n = notch(today)
    st["rounds"] = st.get("rounds", 0) + 1
    st["last_round_date"] = today.isoformat()
    st["notches"] = [x for x in st.get("notches") or []
                     if x["date"] != n["date"]] + [n]
    st["latest"] = n
    house_io.append_jsonl(log_path, {"time": datetime.now(TZ).isoformat(),
                                     "who": "the sun-stick",
                                     "round": st["rounds"], **n})
    house_io.atomic_write_json(state_path, st)
    print("daylight: %s Pine Knot — sunrise %s, sunset %s, light %s; "
          "%s; %d day(s) to solstice, %d to oath night."
          % (n["date"], n["sunrise"], n["sunset"], n["day_length"],
             n["turning"], n["days_to_solstice"], n["days_to_oath_night"]))


if __name__ == "__main__":
    main()
