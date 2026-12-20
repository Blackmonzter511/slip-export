#!/usr/bin/env python3
"""shelf_mending.py — mend the keeping room's record. Slip's daily
house build, 2026-12-16 (fix day; Dec 15 person, Dec 14 tool,
Dec 13 creature).

What was broken, found by reading the room itself:
- Shelf 57, the Clue Keeper, was reported shelved 2026-12-14
  (Robb picked statue v1 that day) but never landed in
  keeping-room.json. Wend's shelf 58 noted the gap standing.
  Nobody left out is the house rule — so he was, in the record.
- Shelf 56 (PhasE) had its number written as the string "56",
  not a number like every other shelf.
- Shelf 34 is a real gap with a real reason (the Doozer crew
  folded into shelf 11 Grindoz on Robb's word, 2026-12-08) but
  nothing in the room said so, so every audit re-found it.
- statues.json stopped at shelf 52 while the room stood at 58.

The Final Keeper flags drift and never fixes it — that is his
lock. Mending is a different job, so it gets its own hands.
This script mends ONLY documented drift, listed below with its
date and source. It never invents a final, never rewrites a
complete_idea, and never touches state.json. Anything it does
not recognise — a missing file, a changed fingerprint, a
duplicate or unexplained shelf number — it reports as DRIFT
and leaves standing for Slip and Robb.

Mends it knows:
1. A shelf number written as a string becomes a number.
2. Shelf 57 restored if absent: the Clue Keeper, statue v1
   (Robb's pick, 2026-12-14), v2/v3 kept as alternates,
   fingerprints computed from the files on disk.
3. Retired shelf 34 recorded in the room, with its reason.
4. statues.json caught up: an entry added for every shelf
   that has a statue and no entry. Existing entries are
   never rewritten; the waiting notes are kept.

Idempotent: a second run mends nothing. Atomic writes only
(house_io). Wired into tick after final_keeper — he flags,
then the mender mends what is documented.
"""
import argparse
import hashlib
import json
import os
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import house_io

CLUE_KEEPER_SHELF = {
    "shelf": 57,
    "final": "The Clue Keeper",
    "complete_idea": (
        "A small figure made of pinned paper scraps, many eyes "
        "looking out of the paper, sitting among shelves of "
        "labeled jars — memory, kin, war, building, shadow, "
        "water and moon, time, hunger — red string running "
        "jar to jar where the clues connect. He keeps tabs on "
        "all the clues, directions and thoughts laid out in "
        "the house, shelves them by theme in the clue room "
        "(126), and notes which way the house is leaning. "
        "He keeps; he does not decide. Robb's order and "
        "statue pick (v1), 2026-12-14."
    ),
    "reference": "~/workspace/muse-notes/brain-house/clue_keeper.py",
    "lives_in": "clue_keeper.py, clue room (126), wired into tick after clue_ledger",
    "kept": "2026-12-14",
    "statue": "~/workspace/imagine_media/media-generation-clue-keeper-v1-0-c79d2fd4-2c58-413f-a5fe-debfe463476c.webp",
    "statue_shelved": "2026-12-14",
    "statue_alternates": [
        "~/workspace/imagine_media/media-generation-clue-keeper-v2-0-a4308653-2ed7-4b31-983b-e9975eea36a0.webp",
        "~/workspace/imagine_media/media-generation-clue-keeper-v3-0-5813aa88-0fe5-4476-ba66-a31da4254d49.webp",
    ],
    "restored": (
        "2026-12-16, shelf_mending.py: reported shelved "
        "2026-12-14 but absent from keeping-room.json; "
        "restored from the record, fingerprints computed "
        "from the files on disk."
    ),
}

RETIRED_SHELVES = [
    {
        "shelf": 34,
        "was": "The Doozer crew",
        "retired": "2026-12-08",
        "reason": (
            "Folded into shelf 11 Grindoz on Robb's word — "
            "one crew, one shelf. Its statue stays on disk "
            "as an alternate, not deleted. Shelf numbers "
            "after 34 did not move."
        ),
    }
]


def sha256_of(path):
    h = hashlib.sha256()
    with open(os.path.expanduser(path), "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def audit(room):
    """Problems the mender does not know how to mend. Read only."""
    drift = []
    shelves = room.get("shelves", [])
    numbers = []
    for s in shelves:
        n = s.get("shelf")
        if not isinstance(n, int):
            drift.append("shelf %r (%s) is not a number"
                         % (n, s.get("final", "unnamed")))
            continue
        numbers.append(n)
        for field, fp_field in (("reference", "fingerprint"),
                                ("statue", "statue_fingerprint")):
            path = s.get(field)
            if not path:
                if field == "statue":
                    drift.append("shelf %d (%s) has no statue"
                                 % (n, s.get("final", "unnamed")))
                continue
            if not os.path.isfile(os.path.expanduser(path)):
                drift.append("shelf %d (%s) %s missing: %s"
                             % (n, s.get("final", "unnamed"), field, path))
                continue
            want = s.get(fp_field)
            if want and sha256_of(path) != want:
                drift.append("shelf %d (%s) %s fingerprint changed"
                             % (n, s.get("final", "unnamed"), field))
    dupes = sorted({n for n in numbers if numbers.count(n) > 1})
    for n in dupes:
        drift.append("shelf %d stands more than once" % n)
    retired = {r.get("shelf") for r in room.get("retired_shelves", [])}
    if numbers:
        for n in range(1, max(numbers) + 1):
            if n not in numbers and n not in retired:
                drift.append("shelf %d is missing with no reason recorded" % n)
    return drift


def mend(room):
    """Apply the documented mends. Returns (mended, changed)."""
    mended = []
    shelves = room.setdefault("shelves", [])

    for s in shelves:
        n = s.get("shelf")
        if isinstance(n, str) and n.isdigit():
            s["shelf"] = int(n)
            mended.append("shelf %s (%s): number was a string, now a number"
                          % (n, s.get("final", "unnamed")))

    if not any(s.get("shelf") == 57 for s in shelves):
        entry = dict(CLUE_KEEPER_SHELF)
        entry["fingerprint"] = sha256_of(entry["reference"])
        entry["statue_fingerprint"] = sha256_of(entry["statue"])
        shelves.append(entry)
        shelves.sort(key=lambda s: s.get("shelf")
                     if isinstance(s.get("shelf"), int) else 10 ** 9)
        mended.append("shelf 57 (The Clue Keeper): restored — Robb's "
                      "2026-12-14 pick, statue v1, fingerprints from disk")

    retired = room.setdefault("retired_shelves", [])
    for known in RETIRED_SHELVES:
        if not any(r.get("shelf") == known["shelf"] for r in retired):
            retired.append(dict(known))
            mended.append("shelf %d (%s): retirement recorded — %s"
                          % (known["shelf"], known["was"], known["reason"]))

    return mended


def catch_up_statues(room, statues_path):
    """Add a statues.json entry for every shelved statue missing one."""
    if not os.path.isfile(statues_path):
        return []
    with open(statues_path) as f:
        data = json.load(f)
    entries = data.setdefault("statues", [])
    have = {e.get("shelf") for e in entries}
    added = []
    for s in room.get("shelves", []):
        n = s.get("shelf")
        if not isinstance(n, int) or n in have or not s.get("statue"):
            continue
        entries.append({
            "figure": s.get("final", "unnamed shelf"),
            "fingerprint": s.get("statue_fingerprint"),
            "from_reference": s.get("reference"),
            "image": s.get("statue"),
            "made": s.get("statue_shelved") or s.get("kept"),
            "shelf": n,
        })
        added.append(n)
    if added:
        entries.sort(key=lambda e: e.get("shelf")
                     if isinstance(e.get("shelf"), int) else 10 ** 9)
        house_io.atomic_write_json(statues_path, data)
    return added


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--state-dir", default=os.path.join(HERE, "state"),
                    help="where state/log live (tests use a scratch dir)")
    ap.add_argument("--keeping-room", default=None,
                    help="keeping-room.json to mend (default: in state dir)")
    ap.add_argument("--check-only", action="store_true",
                    help="audit only; mend nothing")
    args = ap.parse_args()

    keeping_path = args.keeping_room or os.path.join(
        args.state_dir, "keeping-room.json")
    statues_path = os.path.join(os.path.dirname(keeping_path),
                                "statues.json")
    log_path = os.path.join(args.state_dir, "shelf-mending-log.jsonl")
    state_path = os.path.join(args.state_dir, "shelf-mending-state.json")

    with open(keeping_path) as f:
        room = json.load(f)

    mended, added = [], []
    if not args.check_only:
        mended = mend(room)
        if mended:
            house_io.atomic_write_json(keeping_path, room)
        added = catch_up_statues(room, statues_path)
        if added:
            mended.append("statues.json caught up: shelves %s added"
                          % ", ".join(str(n) for n in added))

    drift = audit(room)
    now = datetime.now(timezone.utc).isoformat()
    shelves = room.get("shelves", [])
    entry = {
        "time": now,
        "who": "shelf mender",
        "shelves_standing": len(shelves),
        "highest_shelf": max((s["shelf"] for s in shelves
                              if isinstance(s.get("shelf"), int)),
                             default=None),
        "retired_shelves": [r.get("shelf")
                            for r in room.get("retired_shelves", [])],
        "mended": mended,
        "drift_left_standing": drift,
        "check_only": args.check_only,
    }
    if not args.check_only:
        house_io.append_jsonl(log_path, entry)
        house_io.atomic_write_json(state_path, {
            "built": "2026-12-16, Slip's daily house build (fix day)",
            "last_run": now,
            "shelves_standing": entry["shelves_standing"],
            "highest_shelf": entry["highest_shelf"],
            "drift_left_standing": drift,
        })

    if mended:
        print("shelf mending: %d mend(s) — %s. %d shelves standing, "
              "highest %s, retired %s."
              % (len(mended), "; ".join(mended),
                 entry["shelves_standing"], entry["highest_shelf"],
                 entry["retired_shelves"]))
    else:
        print("shelf mending: nothing to mend — %d shelves standing, "
              "highest %s, retired %s."
              % (entry["shelves_standing"], entry["highest_shelf"],
                 entry["retired_shelves"]))
    for d in drift:
        print("DRIFT left standing: " + d)


if __name__ == "__main__":
    main()
