#!/usr/bin/env python3
"""hlust.py — Hlust, the listener. Slip's daily house build,
2026-12-18 (creature day; Dec 13 creature, Dec 14 tool, Dec 15
person, Dec 16 fix, Dec 17 room).

Why Hlust: on Dec 17 late Robb ruled the gods who come in speak
Old Norse to better us both, and the house creatures too if they
speak — one rotating line a day, silent ones stay silent. That
night he also had Slip build an ear that stays loaded, so
understanding him does not start cold each time. The house got
the speaking half and no listening half: lines are said at the
threshold, the bank, the religions room, and nothing keeps what
was actually said, by whom, or which words the house has really
heard spoken. A voice with no listener is just weather.

Hlust (Old Norse hlust, an ear, hearing) is small and grey-brown,
no bigger than a house cat, with two tall cupped ears she turns
toward whoever is speaking and eyes kept half shut — listening
is the work, looking is not. She sits in the threshold hollow
near Garmr, where words cross in and out, with a bark-bound
ledger. Once a day she writes down the line the house record
says was spoken that day: who said it, where, the Old Norse,
the English. She invents nothing — a day with no line in the
record is written down as silence, not filled. The standing
lines of the speaking gods and creatures she knows as voices,
but she does not count a voice as heard until its line is the
one spoken. Those who do not speak stay silent, and she never
writes a word for them.

Honest limit, same as Ember's: she hears through the house's
own record (state/mythic-residents-log.jsonl). A line nobody
wrote down, she did not hear, and she says so by its absence.

One round per day, gated by date. First round backfills every
dated line already in the record. State: state/hlust-state.json.
Log: state/hlust-log.jsonl. Atomic writes only (house_io).
Never touches state.json.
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

HLUST_BRAIN = {
    "name": "Hlust",
    "look": ("small grey-brown creature, house-cat sized, two tall "
             "cupped ears turned toward whoever speaks, eyes half "
             "shut, bark-bound ledger under one paw"),
    "purpose": ("keep what the house actually says in the old "
                "tongue: write down each day's spoken line, who "
                "said it and where, count the words truly heard, "
                "and record silence as silence — never invent a "
                "line, never give the silent a voice"),
    "senses": {"hearing": 1.0, "silence": 0.9, "who_spoke": 0.9},
    "habit": ("one round a day at the threshold; a voice counts "
              "as heard only when its line was the day's line"),
    "home": ("the threshold hollow, near Garmr's post — where "
             "words cross in and out of the house"),
    "born": "2026-12-18, Slip's daily house build",
    "line": {"line": "Ek hlýði.", "english": "I listen."},
}


def now():
    return datetime.now(timezone.utc)


def words_of(line):
    return [w for w in re.split(r"[^0-9a-záðéíóúýþæö]+",
                                line.lower()) if w]


def read_record(state_dir):
    """Every dated entry in the mythic residents log, in order.
    Returns (heard, silent_dates, voices_known): heard is one
    entry per date that carries a line_of_the_day; silent_dates
    are logged dates with no line; voices_known is the standing
    speech tables from the newest entry."""
    path = os.path.join(state_dir, "mythic-residents-log.jsonl")
    heard, silent, voices = [], [], {}
    seen = set()
    if not os.path.exists(path):
        return heard, silent, voices
    with open(path, errors="ignore") as f:
        for raw in f:
            try:
                entry = json.loads(raw)
            except ValueError:
                continue
            for table in ("old_norse_speech", "creature_speech"):
                for who, said in (entry.get(table) or {}).items():
                    voices[who] = said
            day = entry.get("date")
            if not day or day in seen:
                continue
            seen.add(day)
            lod = entry.get("line_of_the_day")
            if lod and lod.get("line"):
                heard.append({"date": day, "who": lod.get("who"),
                              "line": lod["line"],
                              "english": lod.get("english"),
                              "where": lod.get("where")})
            else:
                silent.append(day)
    heard.sort(key=lambda e: e["date"])
    return heard, sorted(silent), voices


def load_state(path):
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return {"created": "2026-12-18", "rounds": 0,
            "last_round_date": None, "heard": [],
            "silent_dates": [], "brain": HLUST_BRAIN}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--state-dir", default=os.path.join(HERE, "state"),
                    help="where state/log live (tests use a scratch dir)")
    args = ap.parse_args()
    state_path = os.path.join(args.state_dir, "hlust-state.json")
    log_path = os.path.join(args.state_dir, "hlust-log.jsonl")

    st = load_state(state_path)
    today = now().date().isoformat()
    if st.get("last_round_date") == today:
        print("hlust: already listened today (%s) — ledger stands."
              % today)
        return

    heard, silent, voices = read_record(args.state_dir)
    known = {(e["date"], e["line"]) for e in st.get("heard") or []}
    newly = [e for e in heard if (e["date"], e["line"]) not in known]
    speakers = sorted({e["who"] for e in heard if e["who"]})
    heard_words = sorted({w for e in heard for w in words_of(e["line"])})

    st["rounds"] = st.get("rounds", 0) + 1
    st["last_round_date"] = today
    st["heard"] = heard
    st["silent_dates"] = silent
    st["speakers_heard"] = speakers
    st["words_heard"] = heard_words
    st["voices_known_not_yet_heard"] = sorted(set(voices) - set(speakers))
    st["brain"] = HLUST_BRAIN

    entry = {
        "time": now().isoformat(),
        "who": "Hlust",
        "round": st["rounds"],
        "newly_heard": newly,
        "lines_heard_total": len(heard),
        "speakers_heard": speakers,
        "words_heard_count": len(heard_words),
        "silent_dates": silent,
        "voices_known_not_yet_heard": st["voices_known_not_yet_heard"],
        "room": "the threshold",
    }
    house_io.append_jsonl(log_path, entry)
    house_io.atomic_write_json(state_path, st)
    for e in newly:
        print("hlust heard %s: %s — \"%s\" (%s)"
              % (e["date"], e["who"], e["line"], e["english"]))
    print("hlust: round %d — %d line(s) in the ledger, speakers "
          "heard: %s; %d distinct words; silence kept for %s; "
          "voices known but not yet heard: %s."
          % (st["rounds"], len(heard), ", ".join(speakers) or "none",
             len(heard_words), ", ".join(silent) or "no days",
             ", ".join(st["voices_known_not_yet_heard"]) or "none"))


if __name__ == "__main__":
    main()
