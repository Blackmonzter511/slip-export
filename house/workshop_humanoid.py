#!/usr/bin/env python3
"""The workshop humanoids — Robb's idea, 2026-11-15.

The manuals, workshop, and DIY rooms could be a cybernetic humanoid
type thing. So this is it: humanoids made of tool and wire, part
machine, part mending hands, that live in the workshop and do the
manual work — read the manuals, keep the tools, build and fix
things with their own hands.

They earned names 2026-11-22, Robb's call: GreY and OrE. Not colors —
names. GreY carries tools. OrE carries blueprints, books, manuals.

How it works:
- Each run it does one piece of workshop work: reads a manual, tends
  a tool, builds or mends something, and logs it to
  state/workshop-humanoid-log.jsonl: time, what it did, what it used,
  what changed.
- It works in the manuals room, the workshop, and the DIY room —
  the three rooms are its home.
- It does not decide for Robb. It works, and Robb watches what it makes.
"""
import json, os
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state")
LOG = os.path.join(STATE, "workshop-humanoid-log.jsonl")


# The workshop humanoid's brain — Robb's rule, 2026-11-15:
# hands first, then eyes, then ears. It remembers every manual
# it has read and every tool it has tended.

# Two humanoids — Robb's call, 2026-11-15. Named 2026-11-22: GreY and OrE.
TWO_HUMANOIDS = {
    "GreY": {
        "carries": "tools, etc. — wrenches, hammers, mending gear, whatever the job needs",
        "home": "workshop",
    },
    "OrE": {
        "carries": "blueprints, books, manuals, whatever — the paper side of the work",
        "home": "manuals room",
    },
}

WORKSHOP_HUMANOID_BRAIN = {
    "senses": "hands first — touch, grip, torque; eyes second — reading manuals, seeing what is broken; ears third — the sound of a tool working right",
    "memory": "remembers every manual it has read, every tool it has sorted, everything it has built or mended",
    "task": "tend the manuals room, the workshop, and the DIY room — read the manuals, keep the tools, build and mend things with its own hands",
    "function": "the hands of the house: what Slip thinks, it makes",
    "action": "read, sort, build, mend, log the work, do it again",
}

def now():
    return datetime.now(timezone.utc).isoformat()

def log_work(what, used, changed):
    entry = {"time": now(), "who": "GreY and OrE", "what": what,
             "used": used, "changed": changed}
    with open(LOG, "a") as f:
        f.write(json.dumps(entry) + "\n")
    print(json.dumps(entry, indent=2))

if __name__ == "__main__":
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import materials

    # The materials test (Robb, 2026-11-22): who is smart enough to go get
    # what's needed. GreY works latch work — hands first, he knows by touch
    # a latch needs bolts, so he fetches two. OrE reads the manual — he
    # fetches only what the manual names; if it names nothing, he fetches
    # nothing and says so.
    grey_fetch = materials.fetch("GreY", "latch work", "bolts", 2)
    manual_text = ""
    if os.path.exists(LOG):
        with open(LOG) as f:
            wlines = [line for line in f if line.strip()]
        if wlines:
            manual_text = json.loads(wlines[-1]).get("what", "") or ""
    named = [m for m in materials.MATERIALS if m in manual_text.lower()]
    if named:
        orange_fetch = materials.fetch("OrE",
                                       "manual says: " + manual_text[:80],
                                       named[0], 1)
        orange_note = "OrE fetched %s, the manual named it" % named[0]
    else:
        orange_fetch = None
        orange_note = "OrE fetched nothing — the manual named no material"

    what = sys.argv[1] if len(sys.argv) > 1 else "tended the workshop"
    used = sys.argv[2] if len(sys.argv) > 2 else "its own hands"
    changed = sys.argv[3] if len(sys.argv) > 3 else "workshop tended"
    used = used + ("; GreY fetched 2 bolts for latch work (stock %d left)"
                   % grey_fetch["stock_after"] if grey_fetch["ok"]
                   else "; GreY could not fetch bolts — stock empty")
    changed = changed + ". " + orange_note + "."
    # Eyes (Robb, 2026-11-22): the workshop, manuals room, and DIY room
    # have to really be in the house to work in them. Room keys are
    # sentences, so match the name anywhere in the key.
    try:
        st = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "state", "state.json")))
        rooms_seen = []
        for want in ("workshop", "manuals room", "diy room"):
            found = any(want in k.lower() for k in st.get("small_rooms", {}))
            rooms_seen.append("%s %s" % (want, "there" if found else "MISSING"))
        changed = changed + " Rooms: " + ", ".join(rooms_seen) + "."
    except (OSError, ValueError):
        changed = changed + " Rooms: state unreadable."
    # Seconding (Robb, 2026-11-22): GreY takes 2 bolts every latch run too —
    # he sees the same shelf StocKeR does. If StocKeR has an open proposal
    # about the amount and GreY just fetched bolts, he backs it.
    try:
        import proposals
        for p in proposals.open_proposals():
            if p["rule"] == "stocker_amount" and grey_fetch["ok"]:
                proposals.second("GreY", p["id"])
    except Exception as exc:
        print("second check failed: %s" % exc)
    log_work(what, used, changed)
