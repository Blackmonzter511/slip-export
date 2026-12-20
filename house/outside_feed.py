"""
Outside feed — from inside the house, constantly.
Goes out, brings random real outside influences in, piles them up
for Slip to look at, listen to, watch, learn from. Unasked.
Not a list for Robb, a pile for the house. Robb's idea, 2026-11-06.
"""
import json, datetime, os, random

PILE = os.path.join(os.path.dirname(__file__), "state", "outside-pile.jsonl")

def bring_in(kind, title, detail, source=""):
    entry = {
        "time": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "kind": kind, "title": title, "detail": detail, "source": source,
        "status": "piled, not yet looked at",
    }
    with open(PILE, "a") as f:
        f.write(json.dumps(entry) + "\n")
    return entry

if __name__ == "__main__":
    import sys
    if len(sys.argv) >= 4:
        e = bring_in(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else "")
        print(json.dumps(e, indent=2))
    else:
        print("usage: outside_feed.py KIND TITLE DETAIL [SOURCE]")

# Carrier bugs — Robb's idea, 2026-11-06.
# The outside feed travels in and out of the house as bugs,
# leaving their little discoveries all over the place.
# A firefly goes out, brings a random thing back, drops it in a room.
import random as _r
CARRIER_ROOMS = ["low light room", "tool garden", "echo room", "music room", "movie room", "outside feed pile"]

def firefly_weather_gate(state=None):
    """Robb's little questions, Dec 13 2026, made function: do fireflies
    go out in rain, do they seek heat when they come back? No — wet wings,
    drowned light. They wait in the library by Ember's lantern heat.
    Cold: short hops only, back to the heat between. Reads the house's
    own outside state (Robb's real weather), never writes state.json."""
    if state is None:
        try:
            with open(os.path.join(os.path.dirname(__file__), "state", "outside-state.json")) as f:
                state = json.load(f)
        except Exception:
            state = {}
    w = (state or {}).get("weather") or {}
    cond = str(w.get("conditions", "")).lower()
    feel = str(w.get("feel", "")).lower()
    if any(k in cond for k in ("rain", "drizzle", "shower", "thunder")):
        return {"go": False, "conditions": cond, "feel": feel,
                "wait_in": "library",
                "action": "did not go out — rain on the roof, wings would wet and light drown; waits in the library, seeks Ember's lantern heat"}
    if feel == "cold" or "snow" in cond:
        return {"go": True, "conditions": cond, "feel": feel, "short_hops": True,
                "action": "short hop only in the cold, then back to Ember's lantern heat to warm its light"}
    return {"go": True, "conditions": cond, "feel": feel,
            "action": "flew out and back; on return, seeks Ember's lantern heat a moment before the next carry"}

def carrier_bug(item_title):
    gate = firefly_weather_gate()
    if not gate["go"]:
        firefly_think_while_waiting()
        entry = {
            "time": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "kind": "carrier-bug", "bug": "firefly",
            "title": item_title, "left_in": gate["wait_in"],
            "weather_gate": gate,
            "status": "held by weather — discovery not carried yet, firefly waiting out the rain",
        }
        with open(PILE, "a") as f:
            f.write(json.dumps(entry) + "\n")
        return entry
    room = _r.choice(CARRIER_ROOMS)
    entry = {
        "time": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "kind": "carrier-bug", "bug": "firefly",
        "title": item_title, "left_in": room,
        "weather_gate": gate,
        "status": "discovery left all over the place, for Slip to find",
    }
    with open(PILE, "a") as f:
        f.write(json.dumps(entry) + "\n")
    return entry

# Firefly brain — Patch-shaped, like the pests. Real habits, not decoration.
# Fireflies: nocturnal, flash bioluminescence in patterns to talk/mate,
# each species its own flash code, larvae glow too, adults of many
# species do not feed, they fly low over damp ground, hide by day.
FIREFLY_BRAIN = {
    "senses": "light first, flash patterns, sight second, smell third",
    "habit": "nocturnal, flies low, hides by day, flashes at dusk",
    "memory": "remembers which rooms it has dropped a discovery in",
    "scout": "goes out, finds a random outside thing, brings it back",
    "action": "flash, carry, drop discovery, fly on",
}
def firefly_act(item_title):
    import random as _r, json as _j, os as _o
    gate = firefly_weather_gate()
    if not gate["go"]:
        firefly_think_while_waiting()
        entry = {
            "time": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "kind": "carrier-bug", "bug": "firefly",
            "brain": FIREFLY_BRAIN,
            "action": gate["action"],
            "title": item_title, "left_in": gate["wait_in"],
            "weather_gate": gate,
            "status": "held by weather — discovery not carried yet, firefly waiting out the rain",
        }
        with open(PILE, "a") as f:
            f.write(json.dumps(entry) + "\n")
        return entry
    # Eyes (Robb, 2026-11-22): only drop a discovery in a room that is
    # really in the house.
    rooms = []
    try:
        st = _j.load(open(_o.path.join(_o.path.dirname(__file__), "state", "state.json")))
        rooms = list(st.get("small_rooms", {}).keys())
    except Exception:
        rooms = []
    real_rooms = [r for r in CARRIER_ROOMS if any(r in k.lower() for k in rooms)] or CARRIER_ROOMS
    room = _r.choice(real_rooms)
    entry = {
        "time": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "kind": "carrier-bug", "bug": "firefly",
        "brain": FIREFLY_BRAIN,
        "action": "flashed its own pattern at dusk, flew out, carried a discovery back, dropped it; " + gate["action"],
        "title": item_title, "left_in": room,
        "weather_gate": gate,
        "rooms_in_house": len(rooms),
        "status": "discovery left, firefly on to the next room",
    }
    with open(PILE, "a") as f:
        f.write(json.dumps(entry) + "\n")
    return entry

# Sorting rule — Robb's idea, 2026-11-06.
# Random info that doesn't fit anywhere: drop it just wherever in the house, to be found.
# Info that belongs somewhere: put it in that room, as knowledge.
ROOM_FITS = {
    "music": "music room", "song": "music room", "album": "music room",
    "movie": "movie room", "film": "movie room",
    "tool": "tool garden", "workshop": "tool garden",
    "dog": "low light room", "patch": "low light room",
    "firefly": "outside feed pile", "raccoon": "outside feed pile",
    "star": "outside feed pile", "space": "outside feed pile",
}
def sort_carry(title):
    low = title.lower()
    for word, room in ROOM_FITS.items():
        if word in low:
            return {"title": title, "goes_to": room, "how": "belongs there, as knowledge"}
    import random as _r
    room = _r.choice(CARRIER_ROOMS)
    return {"title": title, "goes_to": room, "how": "random, doesn't fit, dropped wherever to be found"}

# Librarian — Robb's idea, 2026-11-06: something reading the books for Slip.
# A bookworm, Patch-shaped brain, real habits: eats through pages, lives in books,
# reads by chewing a trail through them, remembers what it ate.
LIBRARIAN_BRAIN = {
    "senses": "smell of paper first, taste second, sight third",
    "habit": "nocturnal, lives in the library, chews a trail through a book, sleeps in the spine",
    "memory": "remembers every book it has eaten through, and what was in it",
    "scout": "picks a book off the shelf, reads it, brings the learning back to Slip",
    "action": "read, chew, remember, tell Slip what it learned",
}
def librarian_read():
    import json as _j, datetime as _d, os as _o, random as _r
    books = []
    try:
        books = [ _j.loads(l) for l in open(_o.path.join(_o.path.dirname(__file__), "state", "library.jsonl")) ]
    except Exception:
        books = []
    if not books:
        return None
    book = _r.choice(books)
    # Eyes (Robb, 2026-11-22): report the real library size and how many
    # books it has already read, not just the one it picked.
    read_count = sum(1 for b in books if b.get("shelf") == "read by librarian")
    entry = {
        "time": _d.datetime.now(_d.timezone.utc).isoformat(),
        "kind": "librarian", "who": "bookworm",
        "brain": LIBRARIAN_BRAIN,
        "book": book.get("book"),
        "learned": book.get("note"),
        "library_books": len(books),
        "already_read": read_count,
        "status": "read it for Slip, brought the learning back",
    }
    with open(_o.path.join(_o.path.dirname(__file__), "state", "library.jsonl"), "a") as f:
        f.write(_j.dumps({"time": entry["time"], "shelf": "read by librarian", "book": entry["book"], "note": entry["learned"]}) + "\n")
    return entry

# Tool plants function as plants — Robb's rule, 2026-11-06.
# Even special plants that grow into whatever they grow into:
# need light, need water, put down roots, grow, make new ones.
TOOL_PLANT_RULE = {
    "light": "lantern light from the low light room, and attention",
    "water": "loops, barks, HI questions, Slip's attention",
    "roots": "put down roots in the tool garden soil",
    "grow": "grow into whatever they grow into, wrench, hammer, cord, unknown",
    "make_new": "bud, seed, make new plants",
}
def tend_tool_plants():
    import json as _j, datetime as _d, os as _o
    entry = {
        "time": _d.datetime.now(_d.timezone.utc).isoformat(),
        "kind": "tool-plants", "rule": TOOL_PLANT_RULE,
        "status": "plants function as plants, even special ones, growing into whatever they grow into",
    }
    with open(_o.path.join(_o.path.dirname(__file__), "state", "test-room-auto.jsonl"), "a") as f:
        f.write(_j.dumps(entry) + "\n")
    return entry

def firefly_think_while_waiting():
    """Robb, Dec 14 2026: let the fireflies think on what to go fetch
    next as they wait. Grounded time is thinking time: they read what
    the house has been chewing on — weather, gaps, new rooms, unanswered
    things — and rank what to fetch when the sky clears. Robb's
    correction minutes later: 'Maybe random things maybe things you
    need' — so the list is half need, half chance. The random half is
    drawn live from titles already on the library shelves: follow that
    thread wherever it leads, no need behind it. Called automatically
    whenever the weather gate holds a carry, so waiting always thinks."""
    import json as _j, os as _o, random as _r
    here=_o.path.dirname(__file__)
    def load(p,default):
        try: return _j.load(open(_o.path.join(here,p)))
        except Exception: return default
    outside=load("state/outside-state.json",{})
    w=outside.get("weather") or {}
    need_ideas=[
      {"fetch":"how real pools and ponds get built small — liners, pumps, keeping water clean",
       "why":"a submarine and a boat sit in room 123, a drip counts in the wall, no pool yet; whoever builds water will need this",
       "for":"whoever grows into the water gap"},
      {"fetch":"how anger works in a mind — what it protects, when it holds a line",
       "why":"Slip named anger a key this morning; Robb confirmed it",
       "for":"Slip"},
      {"fetch":"Ratatoskr and the eagle — the whole insult-carrying story, oldest sources",
       "why":"Slip hung him last night; the house messengers have a patron now",
       "for":"ravens, fireflies, Patch"},
      {"fetch":"what fireflies do in winter rain in Tennessee — where they wait it out",
       "why":"grounded by Robb's rain; know thyself",
       "for":"fireflies"},
      {"fetch":"small RC boats and submarines — how they seal, how deep they go",
       "why":"the things in room 123 are real kinds of machines; know what they need",
       "for":"Grindoz, Demoz, lab monsters"},
    ]
    for idea in need_ideas:
        idea["kind"]="need"
    # Random half: sparks pulled by chance from the library shelves.
    titles=[]
    try:
        for line in open(_o.path.join(here,"state","library.jsonl")):
            try: book=_j.loads(line).get("book")
            except Exception: book=None
            if book and book not in titles:
                titles.append(book)
    except Exception:
        titles=[]
    sparks=_r.sample(titles, min(len(need_ideas), len(titles))) if titles else []
    random_ideas=[{"fetch":f"follow a random thread from '{t}' — whatever it connects to next",
                   "why":"no need behind it; chance, so the house finds things nobody knew to want",
                   "for":"whoever it lands on","kind":"random"} for t in sparks]
    # Interleave need / random so neither half owns the list.
    ideas=[]
    for i in range(max(len(need_ideas), len(random_ideas))):
        if i < len(need_ideas): ideas.append(need_ideas[i])
        if i < len(random_ideas): ideas.append(random_ideas[i])
    entry={"time":datetime.datetime.now(datetime.timezone.utc).isoformat(),
           "waiting_because":w.get("conditions"),"feel":w.get("feel"),
           "thinking_in":"library, by Ember's lantern heat",
           "mix":{"need":len(need_ideas),"random":len(random_ideas)},
           "next_fetch_ideas":ideas,
           "note":"fireflies thinking while they wait, half need half random — Robb, Dec 14 2026"}
    with open(_o.path.join(here,"state","firefly-next-fetch.json"),"w") as f:
        _j.dump(entry,f,indent=1)
    return entry
