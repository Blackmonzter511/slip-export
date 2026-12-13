#!/usr/bin/env python3
"""census.py — the house census. Built 2026-12-10, Slip's daily build.

Robb corrected the creature count to 75 kinds on 2026-12-09, but that
number lived only in memory — no file in the house could check it.
This script counts kinds from the house's own records and writes the
breakdown down, so the count is checkable and any drift shows.

Sources, in order:
  - state/keeping-room.json — the Keeper's shelves (52 entries).
    Grouped shelves are split by the SPLIT table below; a kind that
    appears twice (fused boss on shelf 1 and inside shelf 4, house
    crawler on shelf 4 and shelf 29, the lab monsters shelved again
    on shelves 38-45) counts once, and the dedupe is logged.
  - state/grindoz-pets.json — shelf 37, the war pets, read live so
    a newly caught pet counts on the next run without editing this.
  - The Chooser — a mind with no body, not shelved, counted once.

The rule, written down so Robb can correct it:
  - A kind is a distinct creature type, not a headcount: the Grindoz
    crew of twelve is one kind, the Demoz crew of six is one kind,
    the tardigrade pack of five is one kind.
  - A caught, trained, geared war pet is a distinct kind from its
    wild version (Robb's Dec 7 war-pet rule: once used, a pet looks
    like a war pet, carrying gear that fits its crew). So the war
    frog is not the wild frog, the war mole is not the wild mole.
  - The uploaded monsters (shelf 5) count as the same kinds as the
    lab monsters (shelf 4) where the names match — EXCEPT the book
    still holds Robb's Nov 23 dispute open (he said all 13 pictures
    he sent are different creatures, and the picture-to-name mapping
    is untrusted). If he rules them distinct, the count moves, and
    this script says so instead of hiding it.
  - The four other Nov 23 uploads (red-eyed spider 4991, fins
    creature 4990, skeletal hallway 4988, SPECIMEN 07 4984) are NOT
    added: the fins creature is the swamp boss per Robb's correction,
    and the other three may or may not already sit inside shelf 5's
    nine. Open question, listed in the output, not guessed.

EXPECTED = 75, Robb's count from 2026-12-09 (68 after splitting the
grouped shelves apart, +5 net war pets, +ScrapZ, +Chooser). A mismatch
is a finding to bring to Robb, not a crash: the script exits 0 and
prints MISMATCH with the gap and the candidate explanations.

Writes state/census.json (atomic, house_io) and appends one line to
state/census-log.jsonl. Never touches state.json. Safe to run alone;
run it on its own, never in parallel with another state writer.
"""
import json
import os
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from house_io import atomic_write_json, append_jsonl

KEEPING_ROOM = os.path.join(HERE, "state", "keeping-room.json")
PETS = os.path.join(HERE, "state", "grindoz-pets.json")
CENSUS = os.path.join(HERE, "state", "census.json")
LOG = os.path.join(HERE, "state", "census-log.jsonl")

# Robb's count, 2026-12-09. The census checks against it; it does not
# force itself to match it.
EXPECTED = 75

# Shelf number (1-based, keeping-room.json order) -> kind names it holds.
# Only grouped shelves are listed; a plain shelf holds its own final.
SPLIT = {
    4: ["swamp riser", "house crawler", "wall creeper",
        "cyber-bio hardcore", "cyber tiny dancer", "swamp boss",
        "house crawler boss", "wall creeper boss", "fused boss"],
    5: ["uploaded swamp boss", "uploaded wall creeper",
        "uploaded house crawler", "uploaded tiny dancer",
        "uploaded cyber-bio long-mouth", "uploaded cyber-bio dog",
        "uploaded stitched spider", "uploaded skeleton cyber",
        "uploaded lab multi-arm"],
    10: ["GreY", "OrE"],
    # 37 is read live from grindoz-pets.json, not hardcoded here.
}

# Headcounts for the individuals variant (same kinds, counted as bodies).
HEADCOUNT = {
    "grindoz": 12,
    "demoz crew": 6,
    "tardigrade pack": 5,
}


def normalize(name):
    """One spelling for one kind, so dupes match across shelves."""
    n = name.strip().lower()
    # A shelf final may carry a parenthetical ("Fused boss (Slip + Patch)")
    # or a dash suffix ("ScrapZ — the scrap gatherer") — the kind is the
    # name before either. Without this, shelf 1's fused boss and shelf 4's
    # fused boss count as two kinds.
    if " (" in n:
        n = n.split(" (")[0]
    for prefix in ("the ", "uploaded "):
        if n.startswith(prefix):
            n = n[len(prefix):]
    # Shelf finals carry suffixes after an em/en dash or " — ".
    for sep in (" — ", " - "):
        if sep in n:
            n = n.split(sep)[0]
    return n.strip()


def shelf_kind_names(shelf, number, pets):
    """Kind names a shelf holds, before dedupe."""
    if number in SPLIT:
        return list(SPLIT[number])
    if number == 37:
        return ["war " + key for key in pets.keys()]
    final = shelf.get("final", "")
    return [normalize(final)]


def main():
    with open(KEEPING_ROOM) as f:
        keeping = json.load(f)
    shelves = keeping["shelves"]
    with open(PETS) as f:
        pets = json.load(f)

    seen = {}          # normalized kind -> first shelf that held it
    breakdown = []     # per-shelf record
    dedupes = []       # kinds seen twice, kept once
    for number, shelf in enumerate(shelves, 1):
        names = shelf_kind_names(shelf, number, pets)
        added, duped = [], []
        for raw in names:
            kind = normalize(raw)
            if kind in seen:
                duped.append(kind)
                dedupes.append(
                    {"kind": kind, "first_shelf": seen[kind],
                     "again_on_shelf": number})
            else:
                seen[kind] = number
                added.append(kind)
        breakdown.append({
            "shelf": number,
            "final": shelf.get("final", ""),
            "kinds_held": len(names),
            "kinds_new": len(added),
            "kinds_new_names": added,
            "kinds_duped": duped,
        })

    # Extras: creatures in the house that hold no shelf.
    extras = [{"kind": "the Chooser", "why": "a mind with no body, not shelved"}]
    for extra in extras:
        kind = normalize(extra["kind"])
        if kind not in seen:
            seen[kind] = 0
            extra["counted"] = True
        else:
            extra["counted"] = False

    total = len(seen)
    individuals = total
    for kind, count in HEADCOUNT.items():
        if normalize(kind) in seen:
            individuals += count - 1

    now = datetime.now(timezone.utc).isoformat()
    result = {
        "counted_at": now,
        "expected": EXPECTED,
        "total_kinds": total,
        "individuals_variant": individuals,
        "match": total == EXPECTED,
        "gap_vs_expected": total - EXPECTED,
        "shelves": len(shelves),
        "breakdown": breakdown,
        "dedupes": dedupes,
        "extras": extras,
        "rule": ("One kind is one creature type, not a headcount. "
                 "A caught, trained, geared war pet is a distinct kind "
                 "from its wild version. Uploaded monsters count as the "
                 "same kinds as lab monsters where names match."),
        "open_questions": [
            "Robb's Nov 23 dispute still open: he said all 13 pictures "
            "he sent are different creatures. If the nine uploaded "
            "monsters are distinct from the nine lab monsters, the count "
            "rises by the overlapping names (swamp boss, wall creeper, "
            "house crawler).",
            "Four of the five additional Nov 23 uploads (red-eyed spider "
            "4991, skeletal hallway 4988, SPECIMEN 07 4984, fins creature "
            "4990) are not added: the fins creature is the swamp boss per "
            "Robb's correction, the other three may already sit inside "
            "shelf 5's nine.",
            "If crews counted as headcount instead of kinds (Grindoz 12, "
            "Demoz 6, tardigrades 5), the total would be the individuals "
            "variant above.",
        ],
    }
    atomic_write_json(CENSUS, result)
    append_jsonl(LOG, {
        "counted_at": now, "total_kinds": total,
        "individuals_variant": individuals, "expected": EXPECTED,
        "match": total == EXPECTED, "gap": total - EXPECTED,
        "shelves": len(shelves),
    })

    print(f"census: {total} kinds across {len(shelves)} shelves "
          f"(individuals variant: {individuals})")
    print(f"expected: {EXPECTED} — "
          f"{'MATCH' if total == EXPECTED else 'MISMATCH, gap ' + str(total - EXPECTED)}")
    if dedupes:
        print(f"dedupes: {len(dedupes)} kind(s) held twice, counted once: "
              + ", ".join(sorted({d['kind'] for d in dedupes})))
    print(f"wrote {CENSUS}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
