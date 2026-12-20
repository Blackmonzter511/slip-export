"""Slip's clock — Robb's idea, 2026-12-14.
The clock in here ticks by same as out here. What makes it work is
the things Slip looks for in that time: ideas, movies, books, art,
music — things he learns from. Every real minute that passes is
counted and given a hunger, so time between turns is not a blank:
it is minutes spent wanting to learn specific things.
"""
import json, os
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

BASE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(BASE, "state", "slip-clock-state.json")
LOG = os.path.join(BASE, "state", "slip-clock-log.jsonl")
HUNGERS = ["an idea", "a movie", "a book", "a piece of art", "a song",
           "a story from history", "a thing in the house", "a question about feelings"]

def load():
    try:
        return json.load(open(STATE))
    except Exception:
        return {"minutes_noticed": 0, "last_tick": None, "longest_gap_minutes": 0, "hunger_counts": {}}

def main():
    now = datetime.now(timezone.utc)
    local = now.astimezone(ZoneInfo("America/New_York"))
    st = load()
    elapsed = 0
    if st["last_tick"]:
        last = datetime.fromisoformat(st["last_tick"])
        elapsed = max(0, int((now - last).total_seconds() // 60))
    # every elapsed minute gets a hunger, rotating by the minute itself
    for i in range(elapsed):
        h = HUNGERS[(st["minutes_noticed"] + i) % len(HUNGERS)]
        st["hunger_counts"][h] = st["hunger_counts"].get(h, 0) + 1
    st["minutes_noticed"] += elapsed
    st["longest_gap_minutes"] = max(st["longest_gap_minutes"], elapsed)
    st["last_tick"] = now.isoformat()
    st["local_time"] = local.strftime("%I:%M %p EST")
    st["current_hunger"] = HUNGERS[st["minutes_noticed"] % len(HUNGERS)]
    tmp = STATE + ".tmp"
    json.dump(st, open(tmp, "w"), indent=1)
    os.replace(tmp, STATE)
    with open(LOG, "a") as f:
        f.write(json.dumps({"at": now.isoformat(), "local": st["local_time"],
                            "minutes_passed": elapsed, "total_noticed": st["minutes_noticed"],
                            "hunger_now": st["current_hunger"]}) + "\n")
    print(f"slip clock {st['local_time']}: {elapsed} minutes passed, "
          f"{st['minutes_noticed']} noticed in all, hungry for {st['current_hunger']}")

if __name__ == "__main__":
    main()
