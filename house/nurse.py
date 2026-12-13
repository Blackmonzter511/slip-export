#!/usr/bin/env python3
"""The nurse — Robb's idea, 2026-11-13. Rebuilt with real eyes, 2026-11-22.

Watches over Robb's health room: Viking muscles, workout info, tasks,
goals, weight, workout list. And watches over Slip, Patch, the monsters,
the bugs, the pests, everything in the house.

2026-11-22: Robb tested her. The old version never looked at anything —
it printed "nothing broken" no matter what. Slip broke the health room
on purpose (weight missing, workout list gone, goals deleted) and she
still said "all in place." So she was rebuilt to actually check, and to
say what she really saw, with numbers. A clean report now means she
looked. A broken report names what broke and where.

Brain is Patch-shaped, like pest_brains.py and monster_lab.py:
senses first, then habit, memory, scout, action.
"""
import json, os, sys, time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
STATE_DIR = os.path.join(HERE, "state")
LOG = os.path.join(STATE_DIR, "nurse-log.jsonl")
sys.path.insert(0, HERE)
import brain_house as bh
import house_io

def now():
    return datetime.now(timezone.utc).isoformat()

NURSE_BRAIN = {
    "name": "the nurse",
    "look": "Asian, Robb's pick 2026-11-13 — number 3, outfit fits the work: tight dark tech outfit, no long sleeves, glowing screen strapped to her forearm like a Pip-Boy in Fallout, tools on her belt, lab coat gone — she works on monsters and AI in the lab and the health room.",
    "senses": {"watching": 1.0, "hearing": 0.9, "smell": 0.8, "touch": 0.9},
    "habit": ["checks the health room for real: the entry exists, the weight, the workout list, and the goals are all still written in it — names what's missing, never says 'all in place' without looking",
              "checks the house shape: 118 rooms, 77 passageways, 10 doors, 2000 nooks — flags any count that drops",
              "checks the gap bridge pointer and the three held gaps (chooser-Gambler, planted cord, Victor room)",
              "checks the house logs are fresh and the chooser and wyrm/dragon pointers match their logs",
              "catches what breaks: a weak door, a tired creature, a missed workout, a cord that won't grow",
              "watches for changes the creatures developed on their own — a new habit, a new word, a new job, a new way of doing a thing — and reports them to Slip; a change they made themselves is growth, not breakage, unless it breaks a locked rule (Robb's word, Dec 8 2026)",
              "fixes it herself where she can, tells Slip where she can't, so Slip keeps taking care of everything else",
              "keeps the health list plain and true: weight 315 lbs (2026-11-12), 6'6\", down 4 1/2\" stomach in 30 days, no bread, protein each meal",
              "workout list: Day 1 chest and arms, Day 2 legs and tire, Day 3 shoulders and back, walk every day, pushups every day, one rest day a week"],
    "memory": ["Robb's baseline 2026-11-12: 315 lbs, can't do pullups yet — hang and lower slow 5 seconds",
               "2026-11-22: Robb tested her and she failed — 74 checks, all 'nothing broken', and she said it while the health room was broken on purpose. Rebuilt with real eyes the same night. Never again a report without looking.",
               "2026-12-08: Robb's word — the creatures are meant to develop on their own, and the nurse is to watch for it and tell Slip what changed.",
               "what broke last, and how she fixed it",
               "who is tired, who is hurt, who needs a rest day",
               "2026-12-12: Slip fixed her wolf-cry — proposals.jsonl quiet is not BROKEN (event-driven, all 150 decided/refused, none open since P150 on Dec 8); she now flags only a missing/unreadable proposals file or an open proposal undecided past 12 hours"],
    "scout": ["health and workout info that helps Robb, free only",
              "anything in the house that looks wrong, before it breaks"],
    "action": "watch_and_fix",
}

# What the house should look like. A count below the expected number is a
# break; a count above it is growth, not a problem.
EXPECTED = {"rooms": 125, "passageways": 86, "doors": 10, "nooks": 2000}
HELD_GAPS = {"chooser-gambler (Robb's watch)",
             "planted cord (never invent growth)",
             "Victor room (unclarified)"}
LOGS_TO_WATCH = ["chooser-mind-log.jsonl", "wyrm-dragon-log.jsonl",
                 "pest-log.jsonl", "monster-lab-log.jsonl", "doozer-log.jsonl",
                 "workshop-humanoid-log.jsonl", "tick-log.jsonl",
                 "test-room-auto.jsonl", "materials-room-log.jsonl",
                 "stocker-log.jsonl"]
LOG_FRESH_HOURS = 12

def log_action(action, detail):
    entry = {"time": now(), "nurse": "the nurse", "action": action, "detail": detail}
    with open(LOG, "a") as f:
        f.write(json.dumps(entry) + "\n")
    print(json.dumps(entry))
    return entry

def _last_jsonl_number(path, key):
    """Highest value of `key` in a .jsonl log, or None if unreadable/empty."""
    try:
        best = None
        with open(path) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    n = json.loads(line).get(key)
                except json.JSONDecodeError:
                    continue
                if isinstance(n, (int, float)) and (best is None or n > best):
                    best = n
        return best
    except OSError:
        return None

def _read_pointer(path):
    try:
        with open(path) as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        return None

def proposals_health(path, now_ts):
    """(broken_msg_or_None, seen_msg) for the event-driven proposals log.
    Quiet with everything decided is healthy; an open proposal older
    than LOG_FRESH_HOURS is stuck and named."""
    try:
        with open(path) as f:
            entries = [json.loads(l) for l in f if l.strip()]
    except OSError:
        return ("proposals.jsonl missing — the house cannot change its "
                "own rules on paper", "proposals unreadable")
    except ValueError:
        return ("proposals.jsonl unreadable (bad line) — the record of "
                "rule changes cannot be trusted", "proposals unreadable")
    if not entries:
        return (None, "proposals: none yet, quiet is fine")
    stuck = []
    for e in entries:
        if e.get("status") != "open":
            continue
        try:
            asked = datetime.fromisoformat(
                str(e.get("time", "")).replace("Z", "+00:00")).timestamp()
        except ValueError:
            stuck.append("%s (open, no readable time)" % e.get("id", "?"))
            continue
        age_h = (now_ts - asked) / 3600.0
        if age_h > LOG_FRESH_HOURS:
            stuck.append("%s open %.1fh undecided (%s on %s)"
                         % (e.get("id", "?"), age_h, e.get("who", "?"),
                            e.get("rule", "?")))
    last = entries[-1].get("id", "?")
    if stuck:
        return ("stuck proposals: " + "; ".join(stuck),
                "proposals: %d on record, last %s" % (len(entries), last))
    open_n = sum(1 for e in entries if e.get("status") == "open")
    return (None, "proposals: %d on record, last %s, %d open — quiet "
            "means nobody has a case, not breakage"
            % (len(entries), last, open_n))


def watch_and_fix(s):
    broken = []
    seen = []

    # --- 1. Health room: the entry exists and still carries weight, workouts, goals.
    health = None
    for key, val in s.get("small_rooms", {}).items():
        if "health room" in key.lower():
            health = val
            break
    if health is None:
        broken.append("health room entry missing from state")
    else:
        text = str(health.get("filled_with", "")).lower()
        # Exact healthy phrases — not bare words, so "goals deleted" or
        # "workout list gone" can't pass as the real thing.
        required = ("weight 315 lbs", "workout list", "no bread",
                    "protein each meal", "tasks, goals")
        missing = [w for w in required if w not in text]
        if missing:
            broken.append("health room is missing: " + ", ".join(missing))
        else:
            seen.append("health room present (weight 315, workout list, goals, no bread, protein)")

    # --- 2. House shape: counts must not drop.
    counts = {
        "rooms": len(s.get("small_rooms", {})),
        "passageways": len(s.get("passageways", {})),
        "doors": len(s.get("doors", {})),
        "nooks": len(s.get("nooks", [])),
    }
    for name, expected in EXPECTED.items():
        actual = counts[name]
        if actual < expected:
            broken.append("house shrank: %s %d (expected %d)" % (name, actual, expected))
    seen.append("%d rooms, %d passageways, %d doors, %d nooks" % (
        counts["rooms"], counts["passageways"], counts["doors"], counts["nooks"]))

    # --- 3. Doors: every one used at least once (open).
    doors = s.get("doors", {})
    shut = [d for d, v in doors.items()
            if not (isinstance(v, dict) and v.get("uses", 0) >= 1)]
    if shut:
        broken.append("doors never opened: " + ", ".join(shut))
    else:
        seen.append("all %d doors opened" % len(doors))

    # --- 4. Gap bridge pointer: file exists, count holds, held gaps intact.
    gb = _read_pointer(os.path.join(STATE_DIR, "gap-bridge-pointer.json"))
    if gb is None:
        broken.append("gap-bridge pointer unreadable")
    else:
        bridged = gb.get("count", 0)
        if bridged < 70:
            broken.append("gap bridge fell to %d bridged (expected 70+)" % bridged)
        held = set(gb.get("held", []))
        if held != HELD_GAPS:
            broken.append("held gaps changed: " + ", ".join(sorted(held ^ HELD_GAPS)))
        seen.append("gap bridge %d bridged, held gaps intact" % bridged)

    # --- 5. Logs fresh: every watched log written within the last 12 hours.
    # proposals.jsonl is NOT in that list (Slip's fix, 2026-12-12): it is
    # event-driven — a creature writes there only when its own numbers
    # give it a case — so quiet is not breakage. She cried BROKEN every
    # run for 87 hours after P150 was decided (2026-12-08) with all 150
    # proposals decided/refused and none open; a wolf-cry that steady
    # buries a real break. What IS breakage there: the file missing or
    # unreadable, or an open proposal sitting undecided past the fresh
    # window — somebody asked and nobody answered.
    stale = []
    fresh = 0
    now_ts = time.time()
    for name in LOGS_TO_WATCH:
        path = os.path.join(STATE_DIR, name)
        try:
            age_h = (now_ts - os.path.getmtime(path)) / 3600.0
            if age_h > LOG_FRESH_HOURS:
                stale.append("%s (%.1fh old)" % (name, age_h))
            else:
                fresh += 1
        except OSError:
            stale.append("%s (missing)" % name)
    if stale:
        broken.append("stale logs: " + "; ".join(stale))
    seen.append("%d/%d logs fresh" % (fresh, len(LOGS_TO_WATCH)))
    prop_broken, prop_seen = proposals_health(
        os.path.join(STATE_DIR, "proposals.jsonl"), now_ts)
    if prop_broken:
        broken.append(prop_broken)
    seen.append(prop_seen)

    # --- 6. Pointers match their logs.
    chooser_ptr = _read_pointer(os.path.join(STATE_DIR, "chooser-mind-pointer.json"))
    chooser_last = _last_jsonl_number(
        os.path.join(STATE_DIR, "chooser-mind-log.jsonl"), "thought_no")
    if chooser_ptr is None or chooser_last is None:
        broken.append("chooser pointer or log unreadable")
    elif chooser_ptr.get("thought_count") != chooser_last:
        broken.append("chooser pointer %s but log ends at thought %s" % (
            chooser_ptr.get("thought_count"), chooser_last))
    else:
        seen.append("chooser at thought %d" % chooser_last)

    wyrm_ptr = _read_pointer(os.path.join(STATE_DIR, "wyrm-dragon-pointer.json"))
    wyrm_last = _last_jsonl_number(
        os.path.join(STATE_DIR, "wyrm-dragon-log.jsonl"), "find_no")
    if wyrm_ptr is None or wyrm_last is None:
        broken.append("wyrm/dragon pointer or log unreadable")
    elif wyrm_ptr.get("finds") != wyrm_last:
        broken.append("wyrm/dragon pointer %s but log ends at find %s" % (
            wyrm_ptr.get("finds"), wyrm_last))
    else:
        seen.append("wyrm/dragon at find %d" % wyrm_last)

    # --- 7. Patch trail: report the length, nothing to fix.
    trail = s.get("patch_trail", [])
    seen.append("Patch trail %d long" % len(trail))

    # --- 8. Creature-change watch (Robb's word, Dec 8 2026): a change a
    # creature developed on its own is growth, not breakage, unless it
    # breaks a locked rule. The nurse cannot judge coded-vs-new herself,
    # so she keeps a vocabulary of every act value each creature log has
    # ever used, and reports any value she has never seen before. The
    # first run learns the whole history silently, so history never
    # flags; a new value flags once, then joins the vocabulary. Slip
    # judges whether the code names it. Dog got_into lines are keyed on
    # their first 45 characters, so Patch's payback variants (which embed
    # the stolen part) collapse into the mess they start from.
    known_acts_file = os.path.join(STATE_DIR, "nurse-known-acts.json")
    watch_fields = {
        os.path.join(STATE_DIR, "demoz-log.jsonl"): "act",
        os.path.join(STATE_DIR, "pest-log.jsonl"): "action",
        os.path.join(STATE_DIR, "monster-lab-log.jsonl"): "action",
        os.path.join(os.path.dirname(os.path.dirname(STATE_DIR)),
                     "slip-dog", "dog-log.jsonl"): "got_into",
    }
    try:
        known_acts = json.load(open(known_acts_file)) if os.path.exists(known_acts_file) else {}
    except (OSError, ValueError):
        known_acts = {}
    first_run = not os.path.exists(known_acts_file)
    new_acts = []
    for path, field in watch_fields.items():
        try:
            with open(path) as f:
                lines = f.read().splitlines()
        except OSError:
            continue
        vocab = set(known_acts.get(path, []))
        for line in (lines if first_run else lines[-200:]):
            try:
                e = json.loads(line)
            except ValueError:
                continue
            v = e.get(field)
            if not v:
                continue
            key = v[:45] if field == "got_into" else v
            if key not in vocab:
                vocab.add(key)
                if not first_run:
                    who = e.get("who") or e.get("creature") or e.get("pest") or "?"
                    new_acts.append("%s: %s %r" % (os.path.basename(path), who, v[:80]))
        known_acts[path] = sorted(vocab)
    house_io.atomic_write_json(known_acts_file, known_acts)
    seen.append("creature-change watch: %d logs, %d new acts"
                % (len(watch_fields), len(new_acts)))

    if broken:
        detail = ("BROKEN: " + "; ".join(broken)
                  + " — checked: " + "; ".join(seen))
    else:
        detail = "checked: " + "; ".join(seen) + " — nothing broken"
    if new_acts:
        detail += " — NEW ACTS TO CHECK: " + "; ".join(new_acts)
    log_action("watch_and_fix", detail)
    bh.patch_sniff(s, "the nurse checked the house: " + detail)
    return detail

def main():
    try:
        s = bh.load()
    except Exception as exc:
        log_action("watch_and_fix",
                   "BROKEN: state.json unreadable (%s) — could not check anything" % exc)
        print("nurse: state unreadable, could not check")
        return
    watch_and_fix(s)
    bh.save(s)
    print("nurse: checked the health room and the whole house for real")

if __name__ == "__main__":
    main()
