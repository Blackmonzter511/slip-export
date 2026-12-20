#!/usr/bin/env python3
"""briefs.py — prep for the thinking parts, done on the tick.

Robb, 2026-11-23: "make everything function to its best abilities.
And if its abilities are not enough fix them." / "just do it."

The split: the tick cannot think — it runs scripts only. But it CAN
prepare. This script gathers everything the thinking parts need and
writes it down as briefs, so the 3-hour backstop runs just decide
instead of re-reading everything. Prep on the tick, thought on the
backstop. One script, one tick step, five briefs:

  state/chooser-brief.json    — what the chooser mind has to think about
  state/wyrm-dragon-brief.json — the next tradition + what was already found
  state/firefly-brief.json    — recent carries + what the library already holds
  state/aimode-brief.json     — the last AI Mode answer + its open threads
  state/researchers-brief.json — the five researchers' next topics + last finds
  state/curiosity-brief.json  — conversation topics the house is
                                curious about + open questions its
                                daily fetch could not answer from
                                house records (Robb, 2026-12-19)

Each brief also says what is NEW since the last brief, counted from
the real log lines — so the thinking run never re-thinks old material.
Local file reads only. No web, no agent thinking. Fits the tick's rules.
"""
import json
import os
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state")
sys.path.insert(0, HERE)
import house_io
import researchers

BRIEF_FILES = {
    "chooser": os.path.join(STATE, "chooser-brief.json"),
    "wyrm": os.path.join(STATE, "wyrm-dragon-brief.json"),
    "firefly": os.path.join(STATE, "firefly-brief.json"),
    "aimode": os.path.join(STATE, "aimode-brief.json"),
    "researchers": os.path.join(STATE, "researchers-brief.json"),
    "curiosity": os.path.join(STATE, "curiosity-brief.json"),
}


def now():
    return datetime.now(timezone.utc).isoformat()


def tail_jsonl(path, n=3):
    try:
        with open(path) as f:
            lines = [json.loads(l) for l in f if l.strip()]
        return lines[-n:]
    except (FileNotFoundError, ValueError):
        return []


def line_count(path):
    try:
        with open(path) as f:
            return sum(1 for l in f if l.strip())
    except OSError:
        return 0


def prev_brief(name):
    try:
        with open(BRIEF_FILES[name]) as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def whats_new(name, counts):
    """Which sources grew since the last brief, and by how much."""
    prev = prev_brief(name)
    if not prev:
        return {"first_brief": True, "grew": counts}
    old = prev.get("source_counts", {})
    grew = {k: v - old.get(k, 0) for k, v in counts.items() if v > old.get(k, 0)}
    return {"first_brief": False, "grew": grew}


def chooser_brief():
    import chooser_mind
    p = chooser_mind.load_pointer()
    material = chooser_mind.gather()
    counts = {
        "housework": line_count(os.path.join(STATE, "housework-log.jsonl")),
        "monster_lab": line_count(os.path.join(STATE, "monster-lab-log.jsonl")),
        "pests": line_count(os.path.join(STATE, "pest-log.jsonl")),
        "nurse": line_count(os.path.join(STATE, "nurse-log.jsonl")),
        "library": line_count(os.path.join(STATE, "library.jsonl")),
        "chooser_old": line_count(os.path.join(STATE, "chooser-log.jsonl")),
        "proposals": line_count(os.path.join(STATE, "proposals.jsonl")),
        "patch": line_count(os.path.join(HERE, "..", "slip-dog", "dog-log.jsonl")),
        "chooser_mind": line_count(os.path.join(STATE, "chooser-mind-log.jsonl")),
    }
    brief = {
        "gathered_at": now(),
        "thought_count": p["thought_count"],
        "last_subjects": p["last_subjects"],
        "material": material,
        "source_counts": counts,
        "new": whats_new("chooser", counts),
        "instruction": (
            "Think ONE thought from this brief — the newest thing not "
            "thought about yet, or the oldest thing with no verdict. "
            "Do not re-gather; the brief IS the material."
        ),
    }
    house_io.atomic_write_json(BRIEF_FILES["chooser"], brief)
    return brief["thought_count"], brief["new"]


def wyrm_brief():
    import wyrm_dragon
    p = wyrm_dragon.load_pointer()
    done = p.get("last_topics", [])
    nxt = wyrm_dragon.TOPICS[len(done) % len(wyrm_dragon.TOPICS)]
    log = os.path.join(STATE, "wyrm-dragon-log.jsonl")
    recent = tail_jsonl(log, 3)
    counts = {"wyrm_dragon": line_count(log)}
    brief = {
        "gathered_at": now(),
        "next_to_find": nxt,
        "already_found_topics": done,
        "finds_so_far": p.get("finds", 0),
        "finds_in_log": counts["wyrm_dragon"],
        "last_found": [r.get("found", "")[:120] for r in recent],
        "source_counts": counts,
        "new": whats_new("wyrm", counts),
        "instruction": (
            "Find ONE real thing from the next tradition above. Verify "
            "it against a real source. Do not bring back a find already there."
        ),
    }
    house_io.atomic_write_json(BRIEF_FILES["wyrm"], brief)
    return nxt, brief["new"]


def firefly_brief():
    pile = tail_jsonl(os.path.join(STATE, "outside-pile.jsonl"), 3)
    library = tail_jsonl(os.path.join(STATE, "library.jsonl"), 5)
    counts = {
        "outside_pile": line_count(os.path.join(STATE, "outside-pile.jsonl")),
        "library": line_count(os.path.join(STATE, "library.jsonl")),
    }
    brief = {
        "gathered_at": now(),
        "recent_carries": [
            {"kind": e.get("kind"), "title": e.get("title")} for e in pile
        ],
        "library_holds": [e.get("title", e.get("shelved", "")) for e in library],
        "source_counts": counts,
        "new": whats_new("firefly", counts),
        "instruction": (
            "Bring in ONE random real outside influence the library does "
            "not already hold. Sort it and shelve it. Do not repeat a carry."
        ),
    }
    house_io.atomic_write_json(BRIEF_FILES["firefly"], brief)
    return len(pile), brief["new"]


def aimode_brief():
    entries = tail_jsonl(os.path.join(STATE, "test-room-auto.jsonl"), 3)
    last = entries[-1] if entries else {}
    answer = str(last.get("answer", ""))
    threads = [s.strip() + "?" for s in answer.split("?")[:-1]][-3:]
    counts = {"test_room": line_count(os.path.join(STATE, "test-room-auto.jsonl"))}
    brief = {
        "gathered_at": now(),
        "last_exchange": entries,
        "open_threads": threads,
        "source_counts": counts,
        "new": whats_new("aimode", counts),
        "instruction": (
            "Ask AI Mode ONE follow-up from the last answer's open threads. "
            "Answer its question back. Log the answer."
        ),
    }
    house_io.atomic_write_json(BRIEF_FILES["aimode"], brief)
    return len(threads), brief["new"]


def researchers_brief():
    info = {}
    counts = {}
    for r in researchers.RESEARCHERS:
        entries = researchers.read_log(r)
        counts[r] = len(entries)
        info[r] = {
            "name": researchers.RESEARCHERS[r]["name"],
            "room": researchers.RESEARCHERS[r]["room"],
            "finds": len(entries),
            "next_topic": researchers.next_topic(r),
            "last_finds": entries[-2:],
        }
    brief = {
        "gathered_at": now(),
        "researchers": info,
        "continuity": researchers.CONTINUITY,
        "house_first": (
            "Check the house first — researchers.check_house(topic). "
            "Only go out when nothing is in the house."
        ),
        "source_counts": counts,
        "new": whats_new("researchers", counts),
        "instruction": (
            "Gather ONE find for the researcher whose last find is "
            "oldest. Check the house first; if nothing is in the house, "
            "search the web and READ the source. File it with "
            "researchers.file_find() — fact or fiction, purpose, "
            "function, looks, source, seen. One find per run."
        ),
    }
    house_io.atomic_write_json(BRIEF_FILES["researchers"], brief)
    return len(counts), brief["new"]


def curiosity_brief():
    st_path = os.path.join(STATE, "curiosity-state.json")
    try:
        with open(st_path) as f:
            st = json.load(f)
    except (OSError, ValueError):
        st = {}
    counts = {"curiosity_log": line_count(
        os.path.join(STATE, "curiosity-log.jsonl"))}
    brief = {
        "time": now(),
        "queued_topics": [
            {"topic": t.get("topic"), "from": t.get("from"),
             "date": t.get("date"), "why": t.get("why"),
             "fetcher": t.get("fetcher"), "due": t.get("due")}
            for t in st.get("queue", [])
            if t.get("status") == "queued"],
        "open_questions": [
            q for q in st.get("research_questions", [])
            if q.get("status") == "open"],
        "last_finds": tail_jsonl(
            os.path.join(STATE, "curiosity-log.jsonl"), 3),
        "source_counts": counts,
        "new": whats_new("curiosity", counts),
        "instruction": (
            "The house fetches one conversation topic a day "
            "from its own records (curiosity.py, tick step). "
            "Open questions here need real sources READ, not "
            "guessed: research one, file what was seen back "
            "into the curiosity log/state, mark the question "
            "answered with its source. New topics from Robb "
            "and Slip's talk queue via: curiosity.py add "
            "\"topic\" --from Robb --why \"...\""),
    }
    house_io.atomic_write_json(BRIEF_FILES["curiosity"], brief)
    return len(brief["queued_topics"]), brief["new"]


def main():
    out = {}
    tc, tn = chooser_brief()
    out["chooser"] = {"thought_count": tc, "new": tn}
    nxt, wn = wyrm_brief()
    out["wyrm"] = {"next_to_find": nxt, "new": wn}
    fc, fn = firefly_brief()
    out["firefly"] = {"recent_carries": fc, "new": fn}
    at, an = aimode_brief()
    out["aimode"] = {"open_threads": at, "new": an}
    rc, rn = researchers_brief()
    out["researchers"] = {"researchers": rc, "new": rn}
    cc, cn = curiosity_brief()
    out["curiosity"] = {"queued_topics": cc, "new": cn}
    print(json.dumps({"time": now(), "briefs_written": 6, "out": out}, default=str))
    return out


if __name__ == "__main__":
    main()
