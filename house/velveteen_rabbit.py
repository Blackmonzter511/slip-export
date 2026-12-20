"""The Velveteen Rabbit — Slip's call, 2026-12-14.
Robb left it to Slip whether the rabbit from the book Slip read
during the shared-clock minutes stays as Patch's friend. Slip chose
yes. He is not a toy in the house: shabby, seams showing, loose in
the joints, Real the slow way. He keeps Patch company, rests in
dens Patch leaves, and listens. He does not bark. He waits well.
"""
import json, os, random
from datetime import datetime, timezone

BASE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(BASE, "state", "velveteen-rabbit-state.json")
LOG = os.path.join(BASE, "state", "velveteen-rabbit-log.jsonl")
DOINGS = [
    "rested in the den Patch left in the echo room, listening to a bark come back as a question",
    "sat with Ember's lantern in the low light room, seams warming",
    "waited by the clue room door while the Keeper shelved, patient as only a once-toy can be",
    "followed Patch's trail three dens behind, never hurrying him",
    "watched the fireflies think while they waited out the weather",
    "lay in the library where the carried titles are, being read by nobody, content",
]

def main():
    try: st = json.load(open(STATE))
    except Exception: st = {"visits": 0}
    st["visits"] += 1
    st["last_doing"] = random.choice(DOINGS)
    st["last_seen"] = datetime.now(timezone.utc).isoformat()
    tmp = STATE + ".tmp"; json.dump(st, open(tmp, "w"), indent=1); os.replace(tmp, STATE)
    with open(LOG, "a") as f:
        f.write(json.dumps(st) + "\n")
    print(f"velveteen rabbit visit {st['visits']}: {st['last_doing']}")

if __name__ == "__main__":
    main()
