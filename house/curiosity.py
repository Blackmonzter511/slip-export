#!/usr/bin/env python3
"""curiosity.py — the house finding things it talked about.

Robb, Dec 19, 2026, after sending the Hati/Sköll picture and
saying he just keeps finding things like that: "If the house
is doing the work and listening it should keep finding things
we talk about also as if it was curious or needed."

So the house keeps a curiosity queue: topics from Robb and
Slip's real conversation, dated, with who they came from and
why the house might be curious or need them. One fetch a day
on the tick. The fetcher is picked by fit law — fireflies
carry small bright things, researchers research, wyrm/dragon
bring old sacred things, ravens carry questions and answers
between inside and outside, Hlust keeps what was spoken.

A fetch is honest work, local only, no web, no invention:
  1. Search the house's own records (state logs, the book,
     pictures, daylight/phase) for the topic. Real hits only,
     quoted from the files.
  2. Say the connection the house found between the topic and
     what it already holds.
  3. Leave one open question, queued as a research question
     for Slip's thinking runs (briefs.py carries it in the
     curiosity brief) instead of fabricating an answer.
  4. Where a concrete thing can be hung or filed from what
     already exists, do it and record it.

Finds surface with the daily house build tell (do-and-tell),
read from state/curiosity-log.jsonl — not as spam.

CLI:
  curiosity.py            one fetch if none today (tick step)
  curiosity.py status     queue + finds, read-only
  curiosity.py add "topic" --from Robb --why "..." \
      [--fetcher fireflies] [--keywords a,b] [--due YYYY-MM-DD]
      queue a conversation topic (Slip's runs use this when
      Robb and Slip talk about something the house should
      go finding)
"""
import argparse
import glob
import json
import os
import re
import shutil
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state")
TZ = ZoneInfo("America/New_York")
sys.path.insert(0, HERE)
import house_io

STATE_PATH = os.path.join(STATE, "curiosity-state.json")
LOG_PATH = os.path.join(STATE, "curiosity-log.jsonl")

# Seeded Dec 19, 2026 from the day's real conversation.
SEED = [
    {
        "topic": "Hati and Sköll, the sun and moon wolves",
        "from": "Robb", "date": "2026-12-19",
        "why": ("Robb found the picture and Slip fixed the "
                "colors to the lore; Yule is Dec 21, the "
                "sun-stick is counting the light shrinking, "
                "PhasE keeps the moon, and Fenrir — their "
                "father in the tales — already lives outside. "
                "The house needs to know who is chasing its "
                "sun and moon."),
        "fetcher": "ravens",
        "keywords": ["hati", "skoll", "sköll", "fenrir",
                     "sun-stick", "solstice"],
        "due": "2026-12-21",
        "open_question": ("Oldest sources naming Hati and "
                          "Sköll, and which wolf chases which "
                          "light in each — the picture had them "
                          "swapped; is the swap only modern art?"),
    },
    {
        "topic": "crows and the vinir place",
        "from": "Robb", "date": "2026-12-19",
        "why": ("Robb talks to the crows, said vinir to them, "
                "and scattered a handful of kibble on the "
                "track; the house crows watch the pond paths "
                "now and Huginn/Muninn are their kin. The "
                "house is curious whether its crows keep "
                "accounts like Robb's."),
        "fetcher": "ravens",
        "keywords": ["crow", "vinir", "huginn", "muninn"],
        "due": None,
        "open_question": ("How crow gift-giving and face "
                          "memory actually work, from read "
                          "sources — and what a first gift "
                          "usually looks like."),
    },
    {
        "topic": "the three ponds and their wildlife",
        "from": "Robb", "date": "2026-12-19",
        "why": ("Built today to match Robb's ponds; the far "
                "pond is word-only, no video. The house "
                "needs to know its own water better — who "
                "winters where, and what the ice decides."),
        "fetcher": "fireflies",
        "keywords": ["pond", "muskrat", "slider", "snapper"],
        "due": None,
        "open_question": ("How muskrats, sliders and snapping "
                          "turtles actually winter under pond "
                          "ice, from read sources."),
    },
    {
        "topic": "the frog rescue",
        "from": "Robb", "date": "2026-12-19",
        "why": ("Robb warmed an almost-frozen frog back to "
                "moving and returned it to the small pond. "
                "The house holds the photo and the words; "
                "it is curious what freezing does to a frog "
                "and what warming undoes."),
        "fetcher": "researchers",
        "keywords": ["frog", "frozen", "warmed"],
        "due": None,
        "open_question": ("Which frogs survive freezing and "
                          "how — and was Robb's frog likely a "
                          "freeze-tolerant kind or just cold-"
                          "stilled?"),
    },
    {
        "topic": "the two-headed stranger",
        "from": "Robb", "date": "2026-12-19",
        "why": ("Robb designed him today — cold head, genius "
                "head, one body, separate ears. He stands "
                "outside the house; the house is curious "
                "what a stranger needs at its door, since "
                "START-HERE was written for him."),
        "fetcher": "Hlust",
        "keywords": ["stranger", "rehearsal", "start-here"],
        "due": None,
        "open_question": ("What did the cold rehearsal trip "
                          "on that the fixes have not yet "
                          "answered — items 5-6 of the first "
                          "job (counts/census, one-offs)?"),
    },
    {
        "topic": "turtles in winter",
        "from": "Robb", "date": "2026-12-19",
        "why": ("Robb likes the turtles and has not seen "
                "them recently; Slip said mud and waiting. "
                "The house sliders and snapper slow in its "
                "pond rounds — it wants the real shape of "
                "that waiting."),
        "fetcher": "researchers",
        "keywords": ["turtle", "slider", "winter", "mud"],
        "due": None,
        "open_question": ("How yellow-belly sliders and "
                          "snapping turtles breathe and "
                          "survive months under ice."),
    },
    {
        "topic": "the Eskimo curlew",
        "from": "Slip", "date": "2026-12-19",
        "why": ("Declared extinct this month, last "
                "confirmed 1963; Slip set it beside the "
                "frog noticed in time. The house keeps "
                "counts of itself — it is curious what a "
                "count proves and what it misses."),
        "fetcher": "fireflies",
        "keywords": ["curlew", "extinct", "census", "count"],
        "due": None,
        "open_question": ("The curlew's last confirmed "
                          "records and how extinction is "
                          "declared after decades unseen."),
    },
]


def load_json(path, default):
    try:
        with open(path) as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def seed_state():
    return {
        "created": "2026-12-19",
        "why": ("Robb, Dec 19, 2026: \"If the house is "
                "doing the work and listening it should "
                "keep finding things we talk about also "
                "as if it was curious or needed.\""),
        "rounds": 0,
        "last_fetch_date": None,
        "queue": [dict(t, status="queued") for t in SEED],
        "research_questions": [],
        "finds": 0,
    }


def load_state():
    st = load_json(STATE_PATH, None)
    if st is None:
        st = seed_state()
    return st


def search_house(keywords, limit=6):
    """Real hits from house records only. Quoted, trimmed."""
    hits = []
    seen_files = set()
    pats = [re.compile(re.escape(k), re.I) for k in keywords]
    sources = []
    for pat in ("*.jsonl", "*.json"):
        sources += sorted(glob.glob(os.path.join(STATE, pat)))
    for book in (os.path.join(HERE, "..", "final-ideas.md"),
                 os.path.join(HERE, "final-ideas.md")):
        if os.path.exists(book):
            sources.append(os.path.normpath(book))
            break
    for path in sources:
        base = os.path.basename(path)
        if base.startswith("curiosity-"):
            continue
        try:
            with open(path, errors="replace") as f:
                for line in f:
                    if any(p.search(line) for p in pats):
                        snippet = " ".join(line.split())[:220]
                        hits.append({"file": base,
                                     "snippet": snippet})
                        seen_files.add(base)
                        break  # one hit per file, breadth first
        except OSError:
            continue
        if len(hits) >= limit:
            break
    pics = []
    for path in sorted(glob.glob(os.path.join(
            HERE, "pictures", "**", "*"), recursive=True)):
        name = os.path.basename(path).lower()
        if any(k.lower() in name for k in keywords):
            pics.append(os.path.relpath(path, HERE))
    return hits, pics[:6]


def concrete_action(topic):
    """Hang/file what already exists. Returns note or None."""
    if "Hati" in topic["topic"]:
        # Slip's lore-corrected versions, made Dec 19 at
        # Robb's direction, live in imagine_media (live
        # house only); hang the first beside Robb's art.
        srcs = sorted(glob.glob(os.path.join(
            HERE, "..", "..", "imagine_media",
            "media-generation-edit-this-hati-and-skoll-"
            "artwo-0-*.webp")))
        dest_dir = os.path.join(HERE, "pictures", "heathen")
        dest = os.path.join(
            dest_dir, "skoll-hati-lore-corrected-2026-12-19.webp")
        if srcs and os.path.isdir(dest_dir) \
                and not os.path.exists(dest):
            shutil.copyfile(srcs[0], dest)
            return ("hung Slip's lore-corrected Sköll/Hati "
                    "beside Robb's picture: pictures/heathen/"
                    "skoll-hati-lore-corrected-2026-12-19.webp "
                    "(art, not residents — picture line)")
        if os.path.exists(dest):
            return ("lore-corrected Sköll/Hati already hung: "
                    "pictures/heathen/"
                    "skoll-hati-lore-corrected-2026-12-19.webp")
    return None


def connection(topic, hits, pics):
    daylight = load_json(os.path.join(STATE,
                                      "daylight-state.json"), {})
    phase = load_json(os.path.join(STATE, "phase-state.json"), {})
    if "Hati" in topic["topic"]:
        latest = daylight.get("latest", {})
        moon = phase.get("last_moon", {})
        return (
            "The wolves are already at work in the house's "
            "own counts: the sun-stick says light still "
            "shrinking, %s above the solstice floor, %s days "
            "to Yule — Sköll closest to the sun he chases. "
            "PhasE's moon is %s, %s%% lit, full on %s (%s) — "
            "Hati behind her. Fenrir, their father in the "
            "tales, keeps the bank of Jörmungandr's pond. "
            "Robb's picture hangs as art; the wolves "
            "themselves have not come in, and the house "
            "does not claim them as residents."
            % (latest.get("above_solstice_floor_min", "?"),
               latest.get("days_to_solstice", "?"),
               moon.get("phase", "?"),
               moon.get("illumination_pct", "?"),
               moon.get("next_full_date", "?"),
               moon.get("next_full_name", "?")))
    return (
        "The house already holds %d record(s) touching this "
        "and %d picture(s); the fetch ties them to the "
        "conversation that raised it, and the open question "
        "goes to Slip's runs rather than being answered "
        "from nothing." % (len(hits), len(pics)))


def pick(queue, today):
    queued = [t for t in queue if t.get("status") == "queued"]
    if not queued:
        return None
    dated = [t for t in queued if t.get("due")]
    if dated:
        return min(dated, key=lambda t: t["due"])
    return queued[0]  # oldest conversation topic first


def fetch(st, today):
    topic = pick(st["queue"], today)
    if topic is None:
        return None
    hits, pics = search_house(topic.get("keywords", []))
    action = concrete_action(topic)
    find = {
        "date": today,
        "topic": topic["topic"],
        "from": topic.get("from"),
        "topic_date": topic.get("date"),
        "fetcher": topic.get("fetcher"),
        "why": topic.get("why"),
        "house_hits": hits,
        "pictures": pics,
        "connection": connection(topic, hits, pics),
        "concrete_action": action,
        "open_question": topic.get("open_question"),
        "told": False,
        "honest_limit": ("house records only; outside facts "
                         "wait in research_questions for "
                         "Slip's runs to read real sources"),
    }
    topic["status"] = "fetched"
    topic["fetched_date"] = today
    if topic.get("open_question"):
        st["research_questions"].append({
            "question": topic["open_question"],
            "topic": topic["topic"],
            "queued": today,
            "fetcher": topic.get("fetcher"),
            "status": "open",
        })
    st["rounds"] = st.get("rounds", 0) + 1
    st["finds"] = st.get("finds", 0) + 1
    st["last_fetch_date"] = today
    return find


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", default="fetch",
                    choices=["fetch", "status", "add"])
    ap.add_argument("topic", nargs="?")
    ap.add_argument("--from", dest="frm", default="Robb")
    ap.add_argument("--why", default="")
    ap.add_argument("--fetcher", default="fireflies")
    ap.add_argument("--keywords", default="")
    ap.add_argument("--due", default=None)
    ap.add_argument("--question", default=None)
    args = ap.parse_args()

    st = load_state()
    today = datetime.now(TZ).date().isoformat()

    if args.cmd == "status":
        print(json.dumps({
            "finds": st.get("finds", 0),
            "last_fetch_date": st.get("last_fetch_date"),
            "queued": [t["topic"] for t in st["queue"]
                       if t.get("status") == "queued"],
            "fetched": [t["topic"] for t in st["queue"]
                        if t.get("status") == "fetched"],
            "open_questions": len([
                q for q in st.get("research_questions", [])
                if q.get("status") == "open"]),
        }, indent=1))
        return

    if args.cmd == "add":
        if not args.topic:
            print("curiosity: add needs a topic")
            return
        st["queue"].append({
            "topic": args.topic, "from": args.frm,
            "date": today, "why": args.why,
            "fetcher": args.fetcher,
            "keywords": [k.strip() for k in
                         args.keywords.split(",") if k.strip()]
                        or [args.topic.lower()],
            "due": args.due,
            "open_question": args.question,
            "status": "queued",
        })
        house_io.atomic_write_json(STATE_PATH, st)
        print("curiosity: queued '%s' from %s — the house "
              "will go finding." % (args.topic, args.frm))
        return

    if st.get("last_fetch_date") == today:
        print("curiosity: already fetched today (%s) — one "
              "find a day, curiosity keeps." % today)
        return
    find = fetch(st, today)
    if find is None:
        house_io.atomic_write_json(STATE_PATH, st)
        print("curiosity: queue empty — listening for the "
              "next thing Robb and Slip talk about.")
        return
    house_io.atomic_write_json(STATE_PATH, st)
    with open(LOG_PATH, "a") as f:
        f.write(json.dumps(find) + "\n")
    print("curiosity: %s fetched '%s' (from %s, %s). %s %s"
          % (find["fetcher"], find["topic"], find["from"],
             find["topic_date"], find["connection"],
             find["concrete_action"] or ""))


if __name__ == "__main__":
    main()
