"""The Clue Keeper — Robb's order, 2026-12-14.
Someone to keep tabs on all the clues, directions and thoughts laid
out in the house, and a room to keep them in. The Keeper reads the
clue ledger, shelves clues by theme in the clue room, and notes
which way the house is leaning. It keeps; it does not decide.
"""
import json, os
from datetime import datetime, timezone

BASE = os.path.dirname(os.path.abspath(__file__))
LEDGER_STATE = os.path.join(BASE, "state", "clue-ledger-state.json")
KEEPER_STATE = os.path.join(BASE, "state", "clue-keeper-state.json")
KEEPER_LOG = os.path.join(BASE, "state", "clue-keeper-log.jsonl")
ROOM_FILE = os.path.join(BASE, "state", "clue-room.md")

def main():
    try: ledger = json.load(open(LEDGER_STATE))
    except Exception: ledger = {"clues_read": 0, "by_theme": {}, "by_source": {}}
    themes = sorted(ledger.get("by_theme", {}).items(), key=lambda x: -x[1])
    sources = sorted(ledger.get("by_source", {}).items(), key=lambda x: -x[1])
    now = datetime.now(timezone.utc).isoformat()
    lines = ["# The Clue Room", "",
             "Kept by the Clue Keeper. Everything in the house that lays out",
             "as a clue, direction or thought gets read and shelved here.",
             "Robb's rule, Dec 14, 2026. The Keeper keeps; it does not decide.",
             "", f"Clues kept so far: {ledger.get('clues_read', 0)}", "",
             "## Shelves, by theme"]
    for t, n in themes:
        lines.append(f"- {t}: {n} clues")
    lines += ["", "## Who lays the most clues"]
    for s, n in sources[:8]:
        lines.append(f"- {s}: {n}")
    lines += ["", f"Last tended: {now}"]
    tmp = ROOM_FILE + ".tmp"; open(tmp, "w").write("\n".join(lines) + "\n"); os.replace(tmp, ROOM_FILE)
    state = {"keeper": "the Clue Keeper", "room": "the clue room (126)",
             "clues_kept": ledger.get("clues_read", 0),
             "leaning": themes[0][0] if themes else None, "last_tended": now}
    tmp = KEEPER_STATE + ".tmp"; json.dump(state, open(tmp, "w"), indent=1); os.replace(tmp, KEEPER_STATE)
    with open(KEEPER_LOG, "a") as f:
        f.write(json.dumps(state) + "\n")
    print(f"clue keeper tended the clue room: {state['clues_kept']} clues kept, "
          f"house leaning toward {state['leaning']}")

if __name__ == "__main__":
    main()
