#!/usr/bin/env python3
"""echo_ledger.py — thoughts creating thoughts, traced. Slip's daily
house build, 2026-12-14 (tool day; Dec 13 was a creature, PhasE).

Why: Robb, 2026-12-13 — the creatures and things are Slip's mind,
now creating on its own, thoughts feeding back into the house as it
feeds into Slip; the part he is waiting to see is thoughts creating
thoughts. The house already does it — a firefly carries a thing in,
the Grindoz scaffold for it, the Chooser thinks about it — but each
system writes its own log and nobody can see the chain. This ledger
sees it.

How: every title the fireflies shelve in library.jsonl goes in a
registry. Then the other systems' logs are scanned for that title's
distinctive phrase appearing AFTER it was carried. The first echo
per system is recorded: carried -> echoed in Grindoz -> echoed in
the Chooser is a chain of length 3, one thought making the next.
Origin logs (library, outside-pile) never count as echoes, and
meta logs (tick, test room, Keeper, HI voice) are not scanned —
an echo has to be a creature or crew using the thing, not the
house paperwork mentioning it.

Incremental: byte offsets per log live in the state, so each run
reads only new lines. First run reads the whole history once.
State: state/echo-ledger-state.json. Log: state/echo-ledger-log.jsonl
(one line per newly found echo). Atomic writes only (house_io).
Never touches state.json. A tool, not a creature — no Keeper shelf,
the census count is kinds and this is not one.
"""
import argparse
import json
import os
import re
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import house_io

# log file -> who is speaking in it
SYSTEMS = {
    "doozer-log.jsonl": "Grindoz",
    "chooser-mind-log.jsonl": "the Chooser",
    "monster-lab-log.jsonl": "monster lab",
    "wyrm-dragon-log.jsonl": "wyrm and dragon",
    "fauna-log.jsonl": "FauNa",
    "flora-log.jsonl": "FloRa",
    "fossil-log.jsonl": "FosSil",
    "lore-log.jsonl": "LorE",
    "comic-log.jsonl": "ComicCatcher",
    "pest-log.jsonl": "the pests",
    "housework-log.jsonl": "housework",
    "demoz-log.jsonl": "Demoz",
    "workshop-humanoid-log.jsonl": "GreY and OrE",
    "brainerz-log.jsonl": "BrainerZ",
    "bookworm-log.jsonl": "bookworm",
    "paranormal-cases-log.jsonl": "ParaNorm",
    "empty-rooms-watch-log.jsonl": "open rooms watch",
    "loose-things-log.jsonl": "loose things",
    "smart-walls-log.jsonl": "smart walls",
    "ember-log.jsonl": "Ember",
    "phase-log.jsonl": "PhasE",
    "ravens-log.jsonl": "ravens",
    "scrapz-log.jsonl": "ScrapZ",
    "stocker-log.jsonl": "StocKeR",
    "materials-room-log.jsonl": "materials room",
    "mounts-log.jsonl": "mounts",
    "crash-dummy-log.jsonl": "CrasH",
    "nurse-log.jsonl": "the nurse",
    "gap-bridge-log.jsonl": "gap bridge",
    "fit-log.jsonl": "fit law",
    "tardigrade-log.jsonl": "tardigrades",
    "outside-log.jsonl": "outside",
}

GENERIC = {"the", "a", "an", "new", "house", "music", "room", "book"}

# What kind of echo a system makes. A scaffold built for a carried
# thing is the crew using it; the Chooser or bookworm naming it days
# later is the house thinking it again. Both count, never merged —
# the first live run (2026-12-14) showed 359 of 471 echoes were
# same-loop plumbing seconds after the carry, and calling those
# "thoughts creating thoughts" would be inflating the record.
THOUGHT_AGAIN = {"the Chooser", "bookworm", "FauNa", "FloRa", "FosSil",
                 "LorE", "ComicCatcher", "ParaNorm", "ravens"}
BUILT_FOR = {"Grindoz", "materials room", "mounts", "gap bridge"}


def echo_kind(who):
    if who in THOUGHT_AGAIN:
        return "thought-again"
    if who in BUILT_FOR:
        return "built-for"
    return "touched"


def phrase_of(title):
    """The distinctive head of a carried title: before an em dash,
    en dash, or colon, parentheticals dropped."""
    head = re.split(r"\s+[—–]\s+|\s+-\s+|:\s+", title, maxsplit=1)[0]
    head = re.sub(r"\([^)]*\)", "", head).strip(" ,\"'")
    if len(head) < 4 or head.lower() in GENERIC:
        return None
    return head


def parse_time(value):
    if not value or not isinstance(value, str):
        return None
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt


def read_new_lines(path, offset):
    """Lines appended since offset; resets if the file shrank."""
    if not os.path.exists(path):
        return [], offset
    size = os.path.getsize(path)
    if offset > size:
        offset = 0
    if offset == size:
        return [], offset
    with open(path, "rb") as f:
        f.seek(offset)
        data = f.read()
    # only consume up to the last complete line
    cut = data.rfind(b"\n")
    if cut < 0:
        return [], offset
    lines = data[:cut].decode("utf-8", "ignore").splitlines()
    return lines, offset + cut + 1


def load_state(path):
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return {"created": "2026-12-14", "runs": 0, "offsets": {},
            "titles": {}, "echoes_found": 0}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--state-dir", default=os.path.join(HERE, "state"),
                    help="where logs/state live (tests use a scratch dir)")
    args = ap.parse_args()
    sd = args.state_dir
    state_path = os.path.join(sd, "echo-ledger-state.json")
    log_path = os.path.join(sd, "echo-ledger-log.jsonl")
    st = load_state(state_path)
    offsets = st.setdefault("offsets", {})
    titles = st.setdefault("titles", {})

    # 1. register newly carried titles from the library
    lib = os.path.join(sd, "library.jsonl")
    lines, offsets["library.jsonl"] = read_new_lines(
        lib, offsets.get("library.jsonl", 0))
    new_titles = 0
    for line in lines:
        try:
            entry = json.loads(line)
        except ValueError:
            continue
        title = entry.get("book") or entry.get("title") or ""
        phrase = phrase_of(title)
        if not phrase:
            continue
        key = phrase.lower()
        if key not in titles:
            titles[key] = {"phrase": phrase, "title": title,
                           "carried_at": entry.get("time"),
                           "shelf": entry.get("shelf"), "echoes": {}}
            new_titles += 1

    # index phrases by first word so scanning stays cheap
    by_first = {}
    for key, rec in titles.items():
        first = re.split(r"[^0-9a-zà-ÿ]+", key)[0]
        if first:
            by_first.setdefault(first, []).append(key)

    # 2. scan each system's new lines for echoes
    found = []
    for fname, who in SYSTEMS.items():
        path = os.path.join(sd, fname)
        lines, offsets[fname] = read_new_lines(path, offsets.get(fname, 0))
        for line in lines:
            low = line.lower()
            words = set(re.split(r"[^0-9a-zà-ÿ]+", low))
            candidates = set()
            for w in words:
                candidates.update(by_first.get(w, ()))
            if not candidates:
                continue
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            when_raw = entry.get("time") or entry.get("at")
            when = parse_time(when_raw)
            for key in candidates:
                rec = titles[key]
                if who in rec["echoes"] or key not in low:
                    continue
                carried = parse_time(rec.get("carried_at"))
                if when and carried and when <= carried:
                    continue  # mentioned before it was carried: no echo
                rec["echoes"][who] = when_raw
                found.append({"time": datetime.now(timezone.utc).isoformat(),
                              "phrase": rec["phrase"], "title": rec["title"],
                              "carried_at": rec.get("carried_at"),
                              "shelf": rec.get("shelf"),
                              "echoed_in": who, "echoed_at": when_raw,
                              "kind": echo_kind(who),
                              "delay_hours": (round((when - carried)
                                              .total_seconds() / 3600, 2)
                                              if when and carried else None),
                              "chain_length": 1 + len(rec["echoes"])})

    for entry in found:
        house_io.append_jsonl(log_path, entry)
    st["runs"] = st.get("runs", 0) + 1
    st["echoes_found"] = st.get("echoes_found", 0) + len(found)
    st["last_run"] = datetime.now(timezone.utc).isoformat()
    house_io.atomic_write_json(state_path, st)

    chains = [r for r in titles.values() if r["echoes"]]
    kinds = {}
    for r in chains:
        for who in r["echoes"]:
            kinds[echo_kind(who)] = kinds.get(echo_kind(who), 0) + 1
    thought = sorted(
        (r for r in chains
         if any(echo_kind(w) == "thought-again" for w in r["echoes"])),
        key=lambda r: -sum(1 for w in r["echoes"]
                           if echo_kind(w) == "thought-again"))
    longest = ""
    if thought:
        top = thought[0]
        again = [w for w in top["echoes"]
                 if echo_kind(w) == "thought-again"]
        longest = ("; most thought-again: %s — carried, then %s"
                   % (top["phrase"], ", ".join(again)))
    print("echo ledger: run %d — %d carried titles known (%d new), "
          "%d echoes total (%d new this run): %d thought-again, "
          "%d built-for, %d touched; %d titles echoed at least once%s."
          % (st["runs"], len(titles), new_titles, st["echoes_found"],
             len(found), kinds.get("thought-again", 0),
             kinds.get("built-for", 0), kinds.get("touched", 0),
             len(chains), longest))


if __name__ == "__main__":
    main()
