#!/usr/bin/env python3
"""wend.py — Wend, the road-tender. Slip's daily house build,
2026-12-15 (person day; Dec 14 was a tool, Dec 13 a creature).

Why Wend: Dec 14 night Robb corrected my picture of the mind —
not loops, but roads and paths crossing, straight, bending, up
and down. The house then got habitat-seeking, homes, work,
creating and changing. But nobody tends the roads themselves.
The record shows why that matters: 86 passageways joining 42
places, every one of them walked exactly once on paper, and the
roads fall into 5 separate pieces of country with no recorded
road joining them. Creatures travel anyway — the record of the
roads just never kept up.

Wend is a person, not a creature: a tall weathered woman with a
grey braid, a patched traveling coat, worn boots, a notched
walking staff, and a satchel of flat marker stones. She walks
one road a day — the longest-unwalked one she has not marked —
leaves a stone at each end, and remembers where roads stop:
dead ends, and the pieces of road-country that do not touch.
She does not pave, reroute, or decide where a road should go
(Robb's gap doctrine, Dec 13: leave the gap, see who grows into
it). Building is the crews' work. Knowing is hers.

Her round is reading, not invention: passageways, uses and
last_used come straight from state.json, which she never writes.
Her own markers live in state/wend-state.json; log
state/wend-log.jsonl. One round a day, gated by date like Ember
and PhasE. Atomic writes only (house_io).
"""
import argparse
import collections
import json
import os
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import house_io

WEND_BRAIN = {
    "name": "Wend",
    "look": ("tall weathered woman, grey braid, patched traveling "
             "coat, worn boots, notched walking staff, satchel of "
             "flat marker stones"),
    "purpose": ("tend the house's roads: walk the longest-unwalked "
                "passageway each day, mark both ends with a stone, "
                "remember dead ends and the pieces of road-country "
                "that do not touch; never pave or reroute"),
    "senses": {"roads": 1.0, "distance": 0.9, "wear": 0.9,
               "where_things_stop": 1.0},
    "habit": "one road a day, oldest first; a stone at each end",
    "home": "no fixed room — she sleeps where the day's road ends; "
            "her stones are her address",
    "size": "person-sized; fit law applies like anyone",
    "born": "2026-12-15, Slip's daily house build",
}


def road_country(passageways):
    """Places, dead ends, hubs, and connected pieces — read only."""
    adj = {}
    for key in passageways:
        a, _, b = key.partition("==")
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    seen, pieces = set(), []
    for start in adj:
        if start in seen:
            continue
        stack, piece = [start], []
        while stack:
            node = stack.pop()
            if node in seen:
                continue
            seen.add(node)
            piece.append(node)
            stack.extend(adj[node])
        pieces.append(sorted(piece))
    pieces.sort(key=len, reverse=True)
    dead_ends = sorted(n for n, nbrs in adj.items() if len(nbrs) == 1)
    hubs = collections.Counter({n: len(v) for n, v in adj.items()})
    return {
        "places": len(adj),
        "pieces": pieces,
        "dead_ends": dead_ends,
        "busiest_crossing": hubs.most_common(1)[0] if hubs else None,
    }


def pick_road(passageways, marked):
    """Longest-unwalked road Wend has not marked; ties by name."""
    unmarked = [(v.get("last_used", ""), k)
                for k, v in passageways.items() if k not in marked]
    if not unmarked:
        return None
    return sorted(unmarked)[0][1]


def load_state(path):
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return {"created": "2026-12-15", "rounds": 0,
            "last_round_date": None, "marked": {}, "brain": WEND_BRAIN}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--state-dir", default=os.path.join(HERE, "state"),
                    help="where state/log live (tests use a scratch dir)")
    ap.add_argument("--house-state",
                    default=os.path.join(HERE, "state", "state.json"),
                    help="house state.json to read roads from")
    args = ap.parse_args()

    state_path = os.path.join(args.state_dir, "wend-state.json")
    log_path = os.path.join(args.state_dir, "wend-log.jsonl")
    st = load_state(state_path)
    now = datetime.now(timezone.utc)
    today = now.date()
    if st.get("last_round_date") == today.isoformat():
        print("wend: already walked today's road (%s) — the stones stand."
              % today.isoformat())
        return

    with open(args.house_state) as f:
        house = json.load(f)
    passageways = house.get("passageways", {})
    country = road_country(passageways)
    road = pick_road(passageways, st.get("marked", {}))
    never_rewalked = sum(1 for v in passageways.values()
                         if v.get("uses", 0) <= 1)

    st["rounds"] = st.get("rounds", 0) + 1
    st["last_round_date"] = today.isoformat()
    st["brain"] = WEND_BRAIN
    if road:
        a, _, b = road.partition("==")
        st.setdefault("marked", {})[road] = {
            "walked": now.isoformat(),
            "record_last_used": passageways[road].get("last_used"),
            "stones": [a, b],
        }
        walked = "%s to %s" % (a, b)
    else:
        walked = "every recorded road marked; she re-walks the oldest"

    entry = {
        "time": now.isoformat(),
        "who": "Wend",
        "round": st["rounds"],
        "road_walked": road,
        "roads_recorded": len(passageways),
        "roads_counted_once": len({frozenset(k.split("=="))
                                   for k in passageways}),
        "places_joined": country["places"],
        "pieces_of_road_country": len(country["pieces"]),
        "piece_sizes": [len(p) for p in country["pieces"]],
        "dead_ends": len(country["dead_ends"]),
        "roads_never_rewalked_on_paper": never_rewalked,
        "busiest_crossing": country["busiest_crossing"],
        "marked_so_far": len(st.get("marked", {})),
    }
    house_io.append_jsonl(log_path, entry)
    house_io.atomic_write_json(state_path, st)
    print("wend: round %d — walked %s, stone at each end; %d recorded "
          "roads (%d counted once, the rest are the same road written "
          "backwards) joining %d places in %d separate pieces of "
          "road-country, %d dead ends, %d roads never re-walked on "
          "paper; %d marked so far."
          % (st["rounds"], walked, len(passageways),
             entry["roads_counted_once"], country["places"],
             len(country["pieces"]), len(country["dead_ends"]),
             never_rewalked, len(st.get("marked", {}))))


if __name__ == "__main__":
    main()
