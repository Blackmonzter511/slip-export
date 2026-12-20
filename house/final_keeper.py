#!/usr/bin/env python3
"""The Final Keeper — Robb's idea, 2026-11-23.

The Final Ideas book needed someone to take care of it, so it got a
creature. It lives in the keeping room — its own room, built 2026-11-23,
next to the library but walled off from it, because the bookworm eats
books and the Keeper's book is not for eating. One door, brass-keyed,
only the Keeper's key opens it.

Look — LOCKED 2026-11-23 (Robb caught the drift in the images): hooded,
weathered old face with white hair at the edges of the hood, quiet and
grave. A quiet hunched figure in a patched coat covered in stitched
pockets, one pocket for each final it keeps. Ink on its fingers that
never washes off. Two ink-dark eyes — the left reads what was agreed,
the right reads what is written, and when they disagree the Keeper sees
the drift. The book chained to its wrist with a brass key on a cord, so
the book can never be lost and never be taken. It writes with a nib it
sharpened itself. NOT bald, NOT blue-grey, NOT young — the library v2
(bald), library v3 (blue-grey face), and keeping-room v2 (younger face)
images drifted and are dead as look references. Locked reference:
workspace/imagine_media/media-generation-final-keeper-keeping-room-v1-0-be5b38b3-7ebd-4b22-99a5-7ed4d7175fdc.jpg.

The keeping room holds the complete idea of whatever is final — not
just the note in the book, the whole thing: the reference file, the
lines in the code where it lives, the fingerprint. Each final gets its
own shelf, recorded in state/keeping-room.json.

Purpose, Robb's call 2026-11-23: tend the Final Ideas book
(~/workspace/muse-notes/final-ideas.md). Its jobs:
  1. When Robb approves a final, write it in the book the same day —
     date, his words, what it is, what it is NOT, the reference file —
     and put the complete idea on its shelf in the keeping room.
  2. Every run, check the book and the shelves against the real files:
     each reference file must exist, and its fingerprint must still
     match.
  3. Never rewrite an entry. If a final changes, add a new dated line.
     If something drifted — a file swapped, a loose word disagreeing
     with the book — mark DRIFT in the log and bring it to Slip. The
     Keeper flags drift; it never fixes drift by itself.
  4. Before any build from an idea, the book is read first. What is
     in the book beats looser words anywhere else.
  5. Keep the bookworm out of the keeping room. The door is
     brass-keyed. Only the Keeper's key opens it.
  6. Sculpt the look solid. Every final gets a little statue on its
     shelf, made from its locked reference at the workbench the Grindoz
     built in the keeping room — small chisels, clay, a tiny kiln. A
     statue is the look made solid: it cannot drift the way a picture
     can. First four, 2026-11-23: the fused boss, the Keeper himself,
     Patch, Rocky. The other nine shelves are next.

Runs on the 3-hour house-instincts loop, step 14, and logs to
state/final-keeper-log.jsonl. Silent unless it finds drift.
"""
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
# Book resolution (2026-12-19, Genius Stranger first job item 2):
# bundle-relative first (house/final-ideas.md ships in the continuity
# bundle), live path as fallback. Live, no final-ideas.md sits beside
# this script, so the live house reads the live book exactly as before.
# In the bundle, reference files that do not ship are reported as
# "not shipped", never as drift — drift must mean true drift.
_BUNDLE_BOOK = os.path.join(HERE, "final-ideas.md")
_LIVE_BOOK = os.path.expanduser("~/workspace/muse-notes/final-ideas.md")
BOOK = _BUNDLE_BOOK if os.path.exists(_BUNDLE_BOOK) else _LIVE_BOOK
BOOK_IS_BUNDLE = BOOK == _BUNDLE_BOOK
SHELVES = os.path.join(HERE, "state", "keeping-room.json")
LOG = os.path.join(HERE, "state", "final-keeper-log.jsonl")

# --- The Keeper's brain: senses, eyes, habit, memory, scout, action ---
KEEPER_BRAIN = {
    "name": "the Final Keeper",
    "species": "keeper, built 2026-11-23, Robb's call",
    "room": "the keeping room",
    "eyes": [
        "left eye reads what was agreed",
        "right eye reads what is written",
        "when they disagree, the Keeper sees the drift",
    ],
    "senses": {"drift": 1.0, "ink": 1.0, "fingerprints": 1.0, "paper": 0.9, "dates": 0.9,
               "form": 1.0},
    "habit": [
        "writes a final in the book the same day Robb approves it",
        "puts the complete idea on its shelf in the keeping room",
        "sculpts a little statue of each final from its locked reference and sets it on its shelf — the look made solid, so it cannot drift",
        "checks the book and the shelves every run, fingerprint by fingerprint",
        "never rewrites an entry — only adds dated lines",
        "flags drift out loud to Slip, never fixes it quiet",
        "keeps the bookworm out — the keeping room door is brass-keyed, only the Keeper's key opens it",
    ],
    "memory": [
        "every final it ever wrote",
        "where each final's reference file lives",
        "what each final is NOT",
        "every drift it ever caught",
        "every statue it ever sculpted",
    ],
    "scout": ["a new final to lock", "a drift to catch", "a shelf to fill",
              "a final with no statue yet"],
    "tools": ["sculpting kit — small chisels, clay, a tiny kiln",
              "workbench in the keeping room, built by the Grindoz"],
    "action": "keep_finals",
}


def now():
    return datetime.now(timezone.utc).isoformat()


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def resolve_ref(ref):
    """Resolve a shelf/book reference: live path, else bundle-relative."""
    full = os.path.expanduser(ref)
    if os.path.exists(full):
        return full
    for cand in (os.path.join(HERE, ref), os.path.join(HERE, "..", ref)):
        if os.path.exists(cand):
            return os.path.normpath(cand)
    return full


def log_action(action, detail):
    entry = {"time": now(), "keeper": "final keeper", "action": action, "detail": detail}
    with open(LOG, "a") as f:
        f.write(json.dumps(entry) + "\n")
    print(json.dumps(entry))
    return entry


def check_book():
    """Read the book, verify every reference file and fingerprint."""
    if not os.path.exists(BOOK):
        log_action("drift", "the Final Ideas book itself is missing from " + BOOK)
        return ["DRIFT: the Final Ideas book itself is missing"]

    text = open(BOOK).read()
    findings = []

    # Reference files with fingerprints: lines like
    # `path` — sha256 `hex`
    for m in re.finditer(r"`([^`]+)`\s*(?:—|-)\s*sha256\s*`([0-9a-f]{64})`", text):
        path, want = m.group(1), m.group(2)
        full = resolve_ref(path)
        if not os.path.exists(full):
            if BOOK_IS_BUNDLE:
                findings.append("not shipped: reference file not in bundle: " + path)
            else:
                findings.append("DRIFT: reference file missing: " + path)
            continue
        got = sha256(full)
        if got != want:
            findings.append("DRIFT: fingerprint changed for " + path)
        else:
            findings.append("held: " + path + " fingerprint matches")

    # The fused boss lock must still be in the lab's writing.
    lab = os.path.join(HERE, "monster_lab.py")
    lab_text = open(lab).read() if os.path.exists(lab) else ""
    if "LOCKED 2026-11-23" in lab_text and "Never two heads" in lab_text:
        findings.append("held: fused boss lock still in monster_lab.py")
    else:
        findings.append("DRIFT: fused boss lock missing from monster_lab.py")

    # Rocky's purposes and gear must still be in his brain.
    sys.path.insert(0, HERE)
    try:
        import pest_brains
        r = pest_brains.PEST_BRAINS["raccoon"]
        if len(r.get("purpose", [])) == 3 and len(r.get("gear", [])) == 2:
            findings.append("held: Rocky keeps all 3 purposes and both pieces of gear")
        else:
            findings.append("DRIFT: Rocky's purposes or gear changed in pest_brains.py")
    except Exception as e:
        findings.append("DRIFT: could not read Rocky's brain: " + str(e))

    return findings


def check_shelves():
    """Check the keeping room shelves — each complete idea intact."""
    if not os.path.exists(SHELVES):
        return ["DRIFT: the keeping room shelves are missing: " + SHELVES]
    data = json.load(open(SHELVES))
    findings = []
    for shelf in data.get("shelves", []):
        ref = shelf.get("reference")
        want = shelf.get("fingerprint")
        name = shelf.get("final", "unnamed shelf")
        if not ref:
            findings.append("held: shelf '%s' needs no file" % name)
        elif shelf.get("reference_shipped") is False:
            # Marked at export (2026-12-19): not in the bundle is not drift.
            findings.append("not shipped: shelf '%s' reference not in bundle: %s"
                            % (name, ref))
        else:
            full = resolve_ref(ref)
            if not os.path.exists(full):
                findings.append("DRIFT: shelf '%s' reference missing: %s" % (name, ref))
            elif want and sha256(full) != want:
                findings.append("DRIFT: shelf '%s' fingerprint changed" % name)
            else:
                findings.append("held: shelf '%s' complete idea intact" % name)
        # The statue is the look made solid (Robb, 2026-12-08): a statue
        # on the shelf is only locked when its fingerprint is recorded
        # and still matches — the Keeper checks it the same way as the
        # reference file. A statue with no fingerprint recorded is a
        # lock not yet made, not drift.
        statue = shelf.get("statue")
        swant = shelf.get("statue_fingerprint")
        if statue and shelf.get("statue_shipped") is False:
            findings.append("not shipped: shelf '%s' statue image not in bundle: %s"
                            % (name, statue))
        elif statue:
            sfull = resolve_ref(statue)
            if not os.path.exists(sfull):
                findings.append("DRIFT: shelf '%s' statue missing: %s" % (name, statue))
            elif not swant:
                findings.append("needs statue fingerprint: shelf '%s'" % name)
            elif sha256(sfull) != swant:
                findings.append("DRIFT: shelf '%s' statue fingerprint changed" % name)
            else:
                findings.append("held: shelf '%s' statue locked" % name)
    return findings


def keep():
    findings = check_book() + check_shelves()
    drift = [f for f in findings if f.startswith("DRIFT")]
    not_shipped = [f for f in findings if f.startswith("not shipped")]
    if drift:
        log_action("drift", "; ".join(findings))
        return "drift found: " + "; ".join(drift)
    log_action("kept", "; ".join(findings))
    if not_shipped:
        return ("all finals held (%d reference(s) not shipped in this bundle)"
                % len(not_shipped))
    return "all finals held"


if __name__ == "__main__":
    print(keep())
