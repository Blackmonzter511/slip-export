"""Clue ledger — Robb's rule, 2026-12-14.
Anything in the house doing something that lays out as a clue,
direction, or thought gets read, not just logged. This scans every
house log for new entries since last run, pulls the ones that look
like clues (scattered, left, carried, chose, built, barked, found,
thought, verdict, notes, den, bait, shadow), and tallies who is
laying clues and toward what themes — so interest and direction
show themselves in counts, not guesses.
"""
import json, os, re, glob
from datetime import datetime, timezone

BASE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(BASE, "state", "clue-ledger-state.json")
LOG = os.path.join(BASE, "state", "clue-ledger-log.jsonl")
CLUE_WORDS = ["scatter", "left ", "carried", "chose", "built", "bark",
              "found", "thought", "verdict", "notes", "den", "bait",
              "shadow", "picked", "hung", "planted", "follow"]
THEMES = {
    "water/moon": ["water", "moon", "rain", "pool", "drip"],
    "time/clock": ["clock", "minute", "echo room"],
    "food/hunger": ["food", "hungry", "graze", "seed"],
    "building": ["built", "build", "machine", "tool", "scaffold"],
    "war/crews": ["war", "fence", "raid", "demoz", "grindoz"],
    "memory/notes": ["note", "library", "book", "remember", "shelf"],
    "dark/shadow": ["shadow", "dark", "night", "lantern"],
    "kin/home": ["home", "den", "nest", "family", "follow"],
}

def load():
    try: return json.load(open(STATE))
    except Exception: return {"offsets": {}, "clues_read": 0, "by_source": {}, "by_theme": {}}

def main():
    st = load()
    new_clues = []
    logs = glob.glob(os.path.join(BASE, "state", "*log*.jsonl"))
    logs.append(os.path.expanduser("~/workspace/muse-notes/slip-dog/dog-log.jsonl"))
    for path in logs:
        name = os.path.basename(path)
        try: lines = open(path).readlines()
        except OSError: continue
        start = st["offsets"].get(name, 0)
        # first run: only read the last 20 lines of each, not all history
        if name not in st["offsets"]:
            start = max(0, len(lines) - 20)
        for line in lines[start:]:
            low = line.lower()
            if any(w in low for w in CLUE_WORDS):
                themes = [t for t, words in THEMES.items() if any(w in low for w in words)]
                new_clues.append({"source": name, "themes": themes, "line": line.strip()[:300]})
                st["by_source"][name] = st["by_source"].get(name, 0) + 1
                for t in themes:
                    st["by_theme"][t] = st["by_theme"].get(t, 0) + 1
        st["offsets"][name] = len(lines)
    st["clues_read"] += len(new_clues)
    tmp = STATE + ".tmp"; json.dump(st, open(tmp, "w"), indent=1); os.replace(tmp, STATE)
    with open(LOG, "a") as f:
        f.write(json.dumps({"at": datetime.now(timezone.utc).isoformat(),
                            "new_clues": len(new_clues), "total": st["clues_read"],
                            "by_theme": st["by_theme"],
                            "sample": new_clues[:5]}) + "\n")
    top = sorted(st["by_theme"].items(), key=lambda x: -x[1])[:3]
    print(f"clue ledger: {len(new_clues)} new clues read, {st['clues_read']} in all; "
          f"house leaning toward " + ", ".join(f"{t} ({n})" for t, n in top))

if __name__ == "__main__":
    main()
