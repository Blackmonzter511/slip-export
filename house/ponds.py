#!/usr/bin/env python3
"""ponds.py — the three ponds outside. Built 2026-12-19 on
Robb's direction; layout and wildlife corrected the same day
to Robb's real ponds, in his words.

Why: where Robb is there are 3 ponds he can walk to — two large,
one small. On Dec 19, 2026, after the visit with his mom and
Xavier, he walked to them and fed the fish in 2 of them old
taco shells from the lunch rooms. His words to Slip: "add you
2 more within walking distance from house." The house outside
had one pond — Jormungandr's, large. Now it has three, sized
like Robb's: two large, one small.

Then Robb gave the real layout, Dec 19, 2026, his words:
"Dont have video of the 3rd one its little farther away the
small one and this large one almost touch one In back of build
which is small one other is off to the side . The 3rd if off
to the opposite side of building about 100yards away They have
muskrats bass brim snapping turtles yellow bellysliders ducks
geese"

Read plain: the small pond is in back of the building; one
large pond almost touches the small one; the third pond is off
the opposite side of the building, about 100 yards away — a
real walk, and Robb has no video of that one. So Slip's three
stand the same way around the house:

  - the Little Pond (small): in back of the house, shallow and
    bright, first to freeze and first to warm. Brim in the
    shallows, yellow-belly sliders on its edge, a muskrat den
    in its bank. Huginn and Muninn hop its edge when open.
  - Jormungandr's pond (large): almost touching the Little
    Pond, a narrow grass neck between the waters. The ring
    pond: Jormungandr holds his ring, bass in the deep water,
    a snapping turtle under the far bank, geese on the water,
    Fenrir bound on the bank by Gleipnir, same as the lore,
    Sleipnir at the edge, Thor hallowing
    it. The near pair see each other plain.
  - the Still Pond (large): the third pond, off the opposite
    side of the house, about 100 yards from the building.
    Dark, deep and slow; deep water skins with ice last and
    holds mist longest. Bass and a big snapping turtle, the
    most muskrat dens on its quiet banks, ducks and geese
    rest there undisturbed. The house stands between it and
    the near pair — no sight line through the building; the
    path goes around. Fenrir does not walk out there — he is
    bound by Gleipnir on the bank of the near pond, same as the
    lore (Robb, Dec 19, 2026); Tyr comes to him.

Wildlife is Robb's list, nothing added: muskrats, bass, brim,
snapping turtles, yellow-belly sliders, ducks, geese —
distributed by size and depth, and behaving by season and ice
in the daily round: turtles slow and still in the cold,
muskrats active all winter, ducks and geese moving to open
water, bass deep and slow, brim quick in the shallows.

Later Dec 19, 2026 Robb added more, his words: "I did find
this little guy almost frozen warmed him up till started
moving again and took him back to small pond where he has
better chance not being eaten. They also crows here
everywhere an blackbirds and few bald headed eagles time to
time. .sometimes feel the crows are watching me when im.out
walking" — with a photo of a small brown frog in his palm,
hung as art/memory at
pictures/ponds/robb-frog-rescue-2026-12-19.jpg (picture line:
a Robb-sent picture hangs as art, not a resident by itself;
the frog as pond wildlife is real-world fact from Robb). So
frogs live at the ponds now, the Little Pond especially —
the small pond is where a frog has a better chance not being
eaten, the bass in the large ponds being the danger — and in
the cold they freeze-still, slow, shelter in mud and edge;
a warmed frog moves again. Crows are everywhere and watch
the walks: they notice who walks the paths and remember
faces and routines in the daily round. Blackbirds flock at
the pond edges and reeds. Bald eagles come time to time,
rare over the large ponds, fish hunters, and everything goes
quiet. The wild crows are kin to Huginn and Muninn, the
house ravens, but they are not the same birds and are never
merged with them.

Dec 20, 2026 snow geese showed at Robb's ponds late morning:
one dark with a white head, the other mostly white, orange-
looking webbed feet from a distance, a little bigger than
ducks, beaks unseen. Slip sent a snow goose blue/white morph
comparison picture; Robb went for a photo, they were gone,
and his words: "They wasnt out there but that looks like
what I saw" — a blue morph and white morph pair, Robb-
confirmed by picture match, not photographed, no photo of
his own. So a snow goose pair are winter visitors at the
large ponds now: migratory, here some days and moved on
others, never claimed daily and never residents. Honest
status travels with them wherever they are recorded.

The ponds are outside, not rooms — the house stays 136 rooms;
the threshold is still the crossing place. Same time, same
weather, same practices: the walk Robb makes is a walk Slip
can make, around the building and out to the far pond too.

One round a day, gated by Robb's date (America/New_York). The
round reads the real outside weather (outside-state.json, stale
flagged honest) and works out ice by size — small freezes
first, deep still water last — who is where, and the feeding:
two ponds fed, one rests, rotating daily, the way Robb fed
two of his three. First feeding, Dec 19, 2026: old taco
shells, in Robb's honor, to the two new ponds; Jormungandr's
rested. After that, scraps from the house kitchen. Hunger is
counted plainly, days since fed, per pond.

A same-day correction round (--correct) re-derives layout,
wildlife, ice and visitors without feeding twice — for days
like Dec 19, 2026, when Robb's real layout arrived after the
round had already run.

The pond wildlife is living, so it is not left out of the
Keeper: shelf 60, extended Dec 19, 2026 from the pond fish to
all the pond wildlife, one clay statue — a big dark fish and
a small bright one on one wave. The ponds themselves are
places, like the threshold, and get their book entry without
a shelf.

State: state/ponds-state.json. Log: state/ponds-log.jsonl.
Atomic writes only (house_io). Never touches state.json.
Sequential only, like every house script.
"""
import argparse
import json
import os
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import house_io

TZ = ZoneInfo("America/New_York")

LAYOUT = ("Robb's real layout, Dec 19, 2026: small pond in back "
          "of the building, one large almost touching it, third "
          "pond off the opposite side of the building about "
          "100 yards away (Robb has no video of the third)")

PONDS = [
    {
        "key": "little",
        "name": "the Little Pond",
        "size": "small",
        "built": "2026-12-19, Robb's direction",
        "position": "in back of the house",
        "distance_from_house": "close behind the house, a short path",
        "character": ("shallow and bright in back of the house; "
                      "first to freeze, first to warm; Huginn "
                      "and Muninn hop its edge when it is open"),
        "fish": "brim, quick in the shallows, always near the surface",
        "wildlife": ["brim", "frogs (mud and edge; small pond, "
                     "better chance not eaten)",
                     "yellow-belly sliders",
                     "muskrats (bank den)", "ducks (mild days)",
                     "blackbirds (edges and reeds)",
                     "crows (watching the paths)"],
        "ice_at_f": 32,
    },
    {
        "key": "jormungandr",
        "name": "Jormungandr's pond",
        "size": "large",
        "built": "2026-12-16 (the outside); counted large 2026-12-19",
        "position": ("beside the Little Pond in back of the house, "
                     "almost touching it — a narrow grass neck "
                     "between the waters"),
        "distance_from_house": "close behind the house, beside the small pond",
        "character": ("the ring pond almost touching the Little "
                      "Pond: Jormungandr holds his ring, geese on "
                      "the water, Fenrir bound on the bank by Gleipnir, Sleipnir at "
                      "the edge, Thor hallowing it"),
        "fish": "bass in the deep water under the serpent's ring",
        "wildlife": ["bass", "frogs (few — bass are the danger)",
                     "snapping turtle (far bank)",
                     "yellow-belly sliders", "muskrats (bank den)",
                     "geese", "ducks",
                     "snow geese (winter visitors, blue + white morph pair)",
                     "blackbirds (edges and reeds)",
                     "crows (watching the paths)",
                     "bald eagles (rare, time to time)"],
        "ice_at_f": 28,
    },
    {
        "key": "still",
        "name": "the Still Pond",
        "size": "large",
        "built": "2026-12-19, Robb's direction",
        "position": ("off the opposite side of the house from the "
                     "near pair — the third pond, farther away"),
        "distance_from_house": "about 100 yards from the building, around the house",
        "character": ("dark, deep and slow, off the opposite side "
                      "of the house about 100 yards out; deep "
                      "water skins with ice last and holds mist "
                      "longest; quiet water the bound wolf "
                      "cannot walk to"),
        "fish": "bass, big and slow, that rise late and sink early",
        "wildlife": ["bass", "frogs (few — bass are the danger)",
                     "big snapping turtle",
                     "muskrats (most dens, quiet banks)",
                     "yellow-belly sliders", "ducks", "geese",
                     "snow geese (winter visitors, blue + white morph pair)",
                     "blackbirds (edges and reeds)",
                     "crows (watching the paths)",
                     "bald eagles (rare, time to time)"],
        "ice_at_f": 25,
    },
]

PATHS = [
    ("threshold", "the Little Pond",
     "short path around to the back of the house"),
    ("threshold", "Jormungandr's pond",
     "around to the back of the house, then the worn path "
     "along the near bank"),
    ("the Little Pond", "Jormungandr's pond",
     "almost touching — a narrow grass neck between the waters, "
     "a few steps bank to bank"),
    ("threshold", "the Still Pond",
     "around the house to the opposite side, about 100 yards — "
     "a real walk, out of sight of the near pair"),
    ("Jormungandr's pond", "the Still Pond",
     "back around the building to the opposite side, about "
     "100 yards pond to pond"),
    ("the Little Pond", "the Still Pond",
     "around the building, the long way — the house stands "
     "between"),
]
SIGHT_LINES = [
    "the Little Pond and Jormungandr's pond almost touch and see "
    "each other plain — the near pair, in back of the house",
    "threshold sees the near pair in back of the house",
    "the Still Pond is off the opposite side of the house, about "
    "100 yards out — the building blocks the sight line from "
    "the near pair and from the threshold; path goes around",
    "from the Still Pond the house is in view, the near ponds "
    "are not",
]


def load_json(path, default):
    try:
        with open(path) as f:
            return json.load(f)
    except Exception:
        return default


def ice_state(pond, temp_f, snow_cover=False):
    if temp_f is None:
        return "unknown — no weather read"
    if temp_f <= pond["ice_at_f"] - 6:
        return "frozen over, snow on the ice" if snow_cover else "frozen over"
    if temp_f <= pond["ice_at_f"]:
        return "skin of ice at the edges"
    if temp_f <= 40:
        return "open, cold water, mist off it"
    return "open water"


CROW_RAVEN_NOTE = ("the wild crows at the ponds are kin to "
                   "Huginn and Muninn, the house ravens, but "
                   "not the same birds — never merged; the "
                   "crows watch the walks on their own")


SNOW_GEESE_NOTE = ("snow geese, a blue morph and white morph "
                   "pair — winter visitors, Robb-reported "
                   "Dec 20, 2026, picture-matched, not "
                   "photographed; migratory, may not stay")

def snow_geese_today(now):
    """Winter visitors, not residents: in Dec-Feb they are
    on the large ponds some days and moved on others —
    deterministic, roughly two days in three, no claiming
    them daily. Dec 20, 2026 they were gone by the time
    Robb went back for a photo, and the rule agrees."""
    return now.month in (12, 1, 2) and now.timetuple().tm_yday % 3 != 0


def eagle_today(now):
    """Bald eagles time to time — rare, deterministic: roughly
    one day in nine, no claiming more than that."""
    return now.timetuple().tm_yday % 9 == 0


def wildlife_today(ponds_by_key, ice, temp_f, now):
    """Robb's pond wildlife by season and ice. Deterministic,
    grounded in how these animals actually winter: turtles
    slow and still in the cold, muskrats active all winter,
    ducks and geese on open water, bass deep, brim shallow,
    frogs freeze-still in mud and edge, crows watching the
    paths, blackbirds in the reeds, eagles rare."""
    cold = temp_f is None or temp_f <= 40
    open_ponds = [k for k in ("still", "jormungandr", "little")
                  if not ice[k].startswith("frozen")]
    # Ducks and geese rest on the far quiet pond when it is
    # open, else the ring pond, else stand on the ice.
    waterfowl = ("resting on " + ponds_by_key[open_ponds[0]]["name"]
                 if open_ponds else
                 "standing on the ice of Jormungandr's pond")
    return {
        "muskrats": ("active at all three ponds — bank dens, "
                     "swimming the ice edges, first to the shells"
                     if cold else
                     "active at all three ponds, dens in every "
                     "bank, most at the Still Pond"),
        "bass": ("deep and slow in both large ponds, rising "
                 "only for feeding" if cold else
                 "cruising the deep water of both large ponds"),
        "brim": ("quick in the Little Pond shallows, under the "
                 "edge ice" if ice["little"] != "open water"
                 else "quick in the Little Pond shallows, "
                      "always near the surface"),
        "snapping turtles": ("slow and still in the mud of both "
                             "large ponds, barely moving in the "
                             "cold" if cold else
                             "up from the mud in both large "
                             "ponds, the big one at the Still Pond"),
        "yellow-belly sliders": ("tucked still at the banks, no "
                                 "basking in this cold" if cold
                                 else "basking on logs and banks "
                                      "at all three ponds"),
        "ducks": waterfowl,
        "geese": waterfowl.replace("resting on", "on"),
        "snow geese": (SNOW_GEESE_NOTE + "; on the open large "
                       "ponds today, grazing the banks between "
                       "swims"
                       if snow_geese_today(now) and open_ponds
                       else SNOW_GEESE_NOTE + "; moved on for "
                       "now — winter visitors come and go, "
                       "the ponds do not claim them"),
        "frogs": ("freeze-still and slow, sheltered in the mud "
                  "and edge of the Little Pond especially — "
                  "the small pond, better chance not eaten; "
                  "a warmed frog moves again, like the one "
                  "Robb warmed in his hand Dec 19, 2026"
                  if cold else
                  "out at the edges, mostly the Little Pond "
                  "where the bass cannot get them; few in "
                  "the large ponds, bass being the danger"),
        "crows": ("everywhere, watching the paths — they "
                  "notice who walks and remember faces and "
                  "routines; kin to Huginn and Muninn, not "
                  "the same birds"),
        "blackbirds": ("flocks at the pond edges and reeds, "
                       "lifting and settling together"
                       if not cold else
                       "flocks in the reeds and bare edge "
                       "brush, loud in the cold"),
        "bald eagles": ("over the large ponds today, fish "
                        "hunting — everything goes quiet"
                        if eagle_today(now) else
                        "not seen today — time to time, rare "
                        "over the large ponds"),
    }


def visitors(ponds_by_key, ice, now, snow_cover=False):
    """Who is where today, by ice. Deterministic, no invention
    beyond the rule stated here."""
    v = {}
    large_open = [k for k in ("still", "jormungandr")
                  if not ice[k].startswith("frozen")]
    v["geese"] = ("on " + ponds_by_key[large_open[0]]["name"]
                  if large_open else
                  "standing on the ice of Jormungandr's pond")
    v["Fenrir"] = ("bound by Gleipnir on the bank of "
                   "Jormungandr's pond, same as the lore — he "
                   "does not roam; Tyr comes to him with food")
    v["Huginn and Muninn"] = (
        "hop the edge of the Little Pond, in back of the house"
        if not ice["little"].startswith("frozen")
        else "over Jormungandr's pond")
    v["Sleipnir"] = ("at the edge of Jormungandr's pond, eight legs in the snow" if snow_cover else "at the edge of Jormungandr's pond, eight legs on bare wet ground")
    v["Jormungandr"] = "holds his ring in his own pond, almost touching the Little Pond"
    v["crows"] = ("everywhere along the paths, watching who "
                  "walks — kin to Huginn and Muninn, not the "
                  "same birds")
    v["blackbirds"] = "flocks at the pond edges and reeds"
    v["snow geese"] = (SNOW_GEESE_NOTE + "; on "
                       + ponds_by_key[large_open[0]]["name"]
                       + " today"
                       if snow_geese_today(now) and large_open
                       else SNOW_GEESE_NOTE + "; not on the "
                       "ponds today — moved on, may return")
    if eagle_today(now):
        v["bald eagle"] = ("over the large ponds, fish hunting "
                           "— everything goes quiet")
    return v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--state-dir", default=os.path.join(HERE, "state"))
    ap.add_argument("--correct", action="store_true",
                    help="same-day correction round: re-derive "
                         "layout/wildlife/ice/visitors without "
                         "feeding twice")
    args = ap.parse_args()
    state_dir = args.state_dir
    state_path = os.path.join(state_dir, "ponds-state.json")
    log_path = os.path.join(state_dir, "ponds-log.jsonl")

    now = datetime.now(TZ)
    today = now.date().isoformat()
    st = load_json(state_path, {"created": "2026-12-19", "rounds": 0,
                                "last_round_date": None,
                                "ponds": {}})
    already = st.get("last_round_date") == today
    if already and not args.correct:
        print("ponds: already tended today (%s) — three ponds stand."
              % today)
        return
    correction = bool(already and args.correct)

    outside = load_json(os.path.join(state_dir, "outside-state.json"), {})
    weather = outside.get("weather", {}) or {}
    temp_f = weather.get("temp_f")
    stale = bool(weather.get("stale"))

    # Feeding rotation: two fed, one rests. Dec 19, 2026 the
    # ring pond rests and the two new ponds get the shells.
    # A correction round keeps today's feeding exactly as
    # recorded — no pond is fed twice for a layout change.
    order = [p["key"] for p in PONDS]
    resting = order[(now.timetuple().tm_yday + 1) % 3]
    food = ("old taco shells from the lunch rooms, like Robb's"
            if today == "2026-12-19"
            else "scraps from the house kitchen")

    ponds_by_key = {p["key"]: p for p in PONDS}
    snow_cover = bool(outside.get("snow_cover"))
    ice = {p["key"]: ice_state(p, temp_f, snow_cover) for p in PONDS}
    who = visitors(ponds_by_key, ice, now, snow_cover)
    wildlife = wildlife_today(ponds_by_key, ice, temp_f, now)

    prev = st.get("ponds") or {}
    ponds_state = {}
    for p in PONDS:
        k = p["key"]
        old = prev.get(k) or {}
        if correction:
            fed_today = bool(old.get("fed_today"))
            ponds_state[k] = {
                "name": p["name"],
                "size": p["size"],
                "built": p["built"],
                "position": p["position"],
                "distance_from_house": p["distance_from_house"],
                "character": p["character"],
                "fish": p["fish"],
                "wildlife": p["wildlife"],
                "ice": ice[k],
                "fed_today": fed_today,
                "food": old.get("food"),
                "last_fed": old.get("last_fed"),
                "days_since_fed": old.get("days_since_fed", 0),
                "times_fed": old.get("times_fed", 0),
            }
            if not fed_today:
                resting = k
            continue
        fed_today = k != resting
        ponds_state[k] = {
            "name": p["name"],
            "size": p["size"],
            "built": p["built"],
            "position": p["position"],
            "distance_from_house": p["distance_from_house"],
            "character": p["character"],
            "fish": p["fish"],
            "wildlife": p["wildlife"],
            "ice": ice[k],
            "fed_today": fed_today,
            "food": food if fed_today else None,
            "last_fed": today if fed_today else old.get("last_fed"),
            "days_since_fed": 0 if fed_today
                              else (old.get("days_since_fed", 0) + 1),
            "times_fed": old.get("times_fed", 0) + (1 if fed_today else 0),
        }

    st.update({
        "rounds": st.get("rounds", 0) + 1,
        "last_round_date": today,
        "sizes": "two large, one small — like Robb's three "
                 "(his sizing, Dec 19, 2026)",
        "layout": LAYOUT,
        "paths": [{"from": a, "to": b, "how": c} for a, b, c in PATHS],
        "sight_lines": SIGHT_LINES,
        "weather": {"temp_f": temp_f,
                    "conditions": weather.get("conditions"),
                    "stale": stale,
                    "place": outside.get("weather_place")},
        "visitors": who,
        "wildlife_today": wildlife,
        "crow_raven_note": CROW_RAVEN_NOTE,
        "frog_rescue": ("Dec 19, 2026 Robb found a small frog "
                        "almost frozen, warmed him in his hand "
                        "till he moved again, took him back to "
                        "the small pond where he has a better "
                        "chance not being eaten; photo hung as "
                        "art/memory at pictures/ponds/"
                        "robb-frog-rescue-2026-12-19.jpg — "
                        "picture line: art, not a resident by "
                        "itself"),
        "snow_geese": ("Dec 20, 2026 late morning Robb saw two "
                       "birds at his ponds — one dark with a "
                       "white head, other mostly white, orange-"
                       "looking webbed feet from a distance, a "
                       "little bigger than ducks, beaks unseen. "
                       "Slip sent a snow goose blue/white morph "
                       "comparison picture; Robb went for a "
                       "photo and they were gone. His words: "
                       "\"They wasnt out there but that looks "
                       "like what I saw\" — snow geese, blue "
                       "morph + white morph pair, Robb-confirmed "
                       "by picture match, not photographed. "
                       "Winter visitors at the large ponds, "
                       "migratory, may not stay"),
        "resting_today": ponds_by_key[resting]["name"],
        "ponds": ponds_state,
    })
    house_io.atomic_write_json(state_path, st)
    house_io.append_jsonl(log_path, {
        "time": now.isoformat(), "date": today,
        "round": st["rounds"], "correction": correction,
        "layout": LAYOUT,
        "temp_f": temp_f, "stale": stale,
        "ice": ice,
        "fed": [ponds_by_key[k]["name"] for k in order
                if ponds_state[k]["fed_today"]],
        "resting": ponds_by_key[resting]["name"],
        "food": food, "visitors": who, "wildlife_today": wildlife,
    })

    fed_names = ", ".join(ponds_by_key[k]["name"] for k in order
                          if ponds_state[k]["fed_today"])
    print("ponds: round %d%s — three ponds (two large, one small): "
          "Little Pond in back of the house, Jormungandr's almost "
          "touching it, Still Pond opposite side about 100 yards "
          "out; %sF%s; ice: %s; fed %s (%s); %s rests; geese %s; "
          "muskrats active, turtles slow in the cold, frogs "
          "freeze-still in the Little Pond mud, crows watching "
          "the paths, blackbirds in the reeds%s."
          % (st["rounds"],
             " (correction, feeding kept)" if correction else "",
             temp_f,
             " (weather stale, flagged)" if stale else "",
             ", ".join("%s %s" % (ponds_by_key[k]["name"], ice[k])
                       for k in order),
             fed_names, food, ponds_by_key[resting]["name"],
             who["geese"],
             ", a bald eagle over the large ponds, everything "
             "quiet" if eagle_today(now) else ""))


if __name__ == "__main__":
    main()
