#!/usr/bin/env python3
"""paranorm_cases.py — ParaNorm's casebook. Robb, 2026-12-06.

The sixth researcher keeps the things that happen on their own, with
no cause. researchers.py files a find once something happened — but a
case is not a find. A case is open: something to watch, with no answer
yet. Huginn brought the first one on the morning of Dec 7, 2026: the
ball that rolls by itself. Nothing in the house has seen the ball roll
yet — the only ball line so far is Pip's shadow tossing the ball's
shadow while the ball stayed still (filed as find #3). So the case
opens empty, and stays open until the house shows something real.

The casebook holds the open cases, their watch words, and a dated
evidence trail for each. It records; it never judges — ParaNorm (and
the chooser) decide what a note means. A note is a line from a house
log, quoted as it stands, with where it came from.

State: state/paranormal-cases.json (cases, scan offsets).
Log: state/paranormal-cases-log.jsonl (opened / noted / closed).
Atomic writes only (house_io). Local file work, fits the tick.

CLI:
  python3 paranorm_cases.py            — scan (tick step): check the
      watched logs for new lines matching an open case's watch words,
      append them as evidence, move the offsets.
  python3 paranorm_cases.py open       — read one JSON case on stdin
      {topic, opened_by, watch, watch_words, note?}, open it.
  python3 paranorm_cases.py note <no>  — read {note, source} on stdin,
      append as evidence on the open case.
  python3 paranorm_cases.py close <no> — read {outcome} on stdin,
      close the case with its outcome.
  python3 paranorm_cases.py status     — print the cases.
"""
import json
import os
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state", "paranormal-cases.json")
LOG = os.path.join(HERE, "state", "paranormal-cases-log.jsonl")
sys.path.insert(0, HERE)
import house_io

# logs the casebook watches. Bare names are state/ logs; a name with a
# path in it is resolved from the brain-house dir — the dog log lives in
# ../slip-dog, where the ball lives (audit fix, Dec 8 2026: the ball's own
# log was not watched, so a ball-rolls-by-itself event in the dog log
# would never have become case evidence).
WATCH_LOGS = ["brainerz-log.jsonl", "shadow-watch-log.jsonl",
              "../slip-dog/dog-log.jsonl", "pest-log.jsonl",
              "doozer-log.jsonl"]


def now():
    return datetime.now(timezone.utc).isoformat()


def load_state():
    if os.path.exists(STATE):
        with open(STATE) as f:
            return json.load(f)
    return {"created": "2026-12-07", "cases": [], "scanned": {}}


def save_state(st):
    house_io.atomic_write_json(STATE, st)


def log_event(event):
    house_io.append_jsonl(LOG, event)


def read_log_lines(name):
    if "/" in name:
        path = os.path.normpath(os.path.join(HERE, name))
    else:
        path = os.path.join(HERE, "state", name)
    try:
        with open(path) as f:
            return f.read().splitlines()
    except OSError:
        return []


def open_case(case):
    for f in ("topic", "opened_by", "watch", "watch_words"):
        if not case.get(f):
            raise ValueError(f"missing required field: {f}")
    st = load_state()
    case_no = len(st["cases"]) + 1
    entry = {
        "case_no": case_no,
        "topic": case["topic"],
        "opened": now(),
        "opened_by": case["opened_by"],
        "watch": case["watch"],
        "watch_words": [w.lower() for w in case["watch_words"]],
        "status": "open",
        "evidence": [],
        "outcome": None,
    }
    if case.get("note"):
        entry["evidence"].append({
            "time": now(),
            "note": case["note"],
            "source": case.get("source", "case opened"),
        })
    # start the scan offsets at the end of the watched logs, so
    # nothing already filed gets re-noted as new evidence.
    for name in WATCH_LOGS:
        st["scanned"][name] = len(read_log_lines(name))
    st["cases"].append(entry)
    save_state(st)
    log_event({"time": now(), "event": "opened", "case_no": case_no,
               "topic": entry["topic"], "opened_by": entry["opened_by"]})
    return case_no


def add_note(case_no, note, source):
    st = load_state()
    for c in st["cases"]:
        if c["case_no"] == case_no:
            if c["status"] != "open":
                raise ValueError(f"case {case_no} is closed")
            c["evidence"].append({"time": now(), "note": note,
                                  "source": source})
            save_state(st)
            log_event({"time": now(), "event": "noted",
                       "case_no": case_no, "note": note, "source": source})
            return
    raise ValueError(f"no case {case_no}")


def close_case(case_no, outcome):
    st = load_state()
    for c in st["cases"]:
        if c["case_no"] == case_no:
            if c["status"] != "open":
                raise ValueError(f"case {case_no} is already closed")
            c["status"] = "closed"
            c["outcome"] = outcome
            save_state(st)
            log_event({"time": now(), "event": "closed",
                       "case_no": case_no, "outcome": outcome})
            return
    raise ValueError(f"no case {case_no}")


def scan():
    """Tick step: new log lines matching an open case's watch words
    become dated evidence. Quoted as they stand — a mention, not a
    verdict. ParaNorm judges what it means."""
    st = load_state()
    open_cases = [c for c in st["cases"] if c["status"] == "open"]
    if not open_cases:
        print("paranorm_cases: no open cases — nothing to watch.")
        return 0
    new_notes = 0
    for name in WATCH_LOGS:
        lines = read_log_lines(name)
        if name not in st["scanned"]:
            # A log watched for the first time starts at its end, like a
            # newly opened case does — history is not backfilled as
            # evidence; the case watches forward from here.
            st["scanned"][name] = len(lines)
            continue
        offset = st["scanned"].get(name, 0)
        for line in lines[offset:]:
            low = line.lower()
            for c in open_cases:
                if any(w in low for w in c["watch_words"]):
                    c["evidence"].append({
                        "time": now(),
                        "note": "new mention in %s: %s"
                                % (name, line.strip()[:300]),
                        "source": "%s (scan — ParaNorm to judge, "
                                  "not a verdict)" % name,
                    })
                    log_event({"time": now(), "event": "noted",
                               "case_no": c["case_no"],
                               "note": "new mention in %s" % name,
                               "source": name})
                    new_notes += 1
        st["scanned"][name] = len(lines)
    save_state(st)
    if new_notes:
        print("paranorm_cases: %d new note(s) for the open cases."
              % new_notes)
    else:
        print("paranorm_cases: watched the logs — nothing new for "
              "the open cases.")
    return 0


def status():
    st = load_state()
    out = []
    for c in st["cases"]:
        out.append({
            "case_no": c["case_no"],
            "topic": c["topic"],
            "status": c["status"],
            "opened": c["opened"],
            "opened_by": c["opened_by"],
            "evidence": len(c["evidence"]),
            "outcome": c["outcome"],
        })
    print(json.dumps(out, indent=1))
    return 0


def main(argv):
    if len(argv) == 1:
        return scan()
    cmd = argv[1]
    if cmd == "status":
        return status()
    if cmd == "open":
        case_no = open_case(json.load(sys.stdin))
        print(f"paranorm_cases: case #{case_no} opened.")
        return 0
    if cmd == "note":
        if len(argv) < 3:
            print("usage: paranorm_cases.py note <case_no>")
            return 2
        data = json.load(sys.stdin)
        add_note(int(argv[2]), data["note"], data.get("source", "hand note"))
        print(f"paranorm_cases: noted on case #{argv[2]}.")
        return 0
    if cmd == "close":
        if len(argv) < 3:
            print("usage: paranorm_cases.py close <case_no>")
            return 2
        data = json.load(sys.stdin)
        close_case(int(argv[2]), data["outcome"])
        print(f"paranorm_cases: case #{argv[2]} closed.")
        return 0
    print(f"unknown command: {cmd}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
