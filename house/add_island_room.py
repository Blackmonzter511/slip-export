#!/usr/bin/env python3
"""Add the island room (room 116) to state.json and the house graph.

Robb's ask, 2026-12-05: make something like the MIT island inside the
house — AIs left alone with nothing to do, who started playing. The
BrainerZ live here. District dreaming: play lives where dreams are
filed. No passageways invented — the gap bridge grows roads to new
rooms the way it always does. Atomic writes only (house_io). Never run
alongside another house script that writes state.json.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import house_io

STATE = os.path.join(HERE, "state", "state.json")
GRAPH = os.path.join(HERE, "state", "house-graph.json")

ROOM = {
    "district": "dreaming",
    "filled_with": (
        "the island room \u2014 sand, a tide-line, and a sea that takes "
        "things. The BrainerZ live here: Pip, Bop, Zib, Mib and Lou, five "
        "small minds with no task at all. They wander, pick things up, put "
        "them down, follow each other, copy each other, stack blocks, toss "
        "the ball, rest, dig in the sand. A ball, five blocks, a ring and a "
        "stick to play with, and a tide that sometimes takes one away out "
        "to sea and sometimes brings a shell or a smooth stone back. No log "
        "to fill, no goal, no verdict \u2014 the house only records where "
        "things end up. Robb's name for them: BrainerZ."
    ),
}

NODES = [
    {"id": "r:island room", "label": "island room", "kind": "room",
     "group": "dreaming",
     "note": "sand, tide-line, sea \u2014 the BrainerZ live here, no task"},
    {"id": "b:Pip", "label": "Pip", "kind": "being", "group": "being",
     "note": "BrainerZ \u2014 first to move, first to try | home: island room"},
    {"id": "b:Bop", "label": "Bop", "kind": "being", "group": "being",
     "note": "BrainerZ \u2014 hands first, thinks with them | home: island room"},
    {"id": "b:Zib", "label": "Zib", "kind": "being", "group": "being",
     "note": "BrainerZ \u2014 watches, then does what it saw | home: island room"},
    {"id": "b:Mib", "label": "Mib", "kind": "being", "group": "being",
     "note": "BrainerZ \u2014 builds little, patient with it | home: island room"},
    {"id": "b:Lou", "label": "Lou", "kind": "being", "group": "being",
     "note": "BrainerZ \u2014 slow, goes where the others are | home: island room"},
]

EDGES = [
    {"from": "r:island room", "to": "b:Pip"},
    {"from": "r:island room", "to": "b:Bop"},
    {"from": "r:island room", "to": "b:Zib"},
    {"from": "r:island room", "to": "b:Mib"},
    {"from": "r:island room", "to": "b:Lou"},
]


def main():
    with open(STATE) as f:
        s = json.load(f)
    assert "island room" not in s["small_rooms"], "island room already there"
    s["small_rooms"]["island room"] = ROOM
    house_io.atomic_write_json(STATE, s)
    print("state.json: island room added, rooms now %d" % len(s["small_rooms"]))

    with open(GRAPH) as f:
        g = json.load(f)
    ids = {n["id"] for n in g["nodes"]}
    for n in NODES:
        if n["id"] not in ids:
            g["nodes"].append(n)
    g["edges"].extend(EDGES)
    g["meta"]["rooms"] = len(s["small_rooms"])
    house_io.atomic_write_json(GRAPH, g)
    print("house-graph.json: nodes now %d, edges now %d, rooms %d"
          % (len(g["nodes"]), len(g["edges"]), g["meta"]["rooms"]))


if __name__ == "__main__":
    main()
