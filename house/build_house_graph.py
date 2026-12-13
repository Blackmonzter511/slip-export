#!/usr/bin/env python3
"""build_house_graph.py — rebuild the public House Graph from state.json.

The graph went stale: built 2026-11-19, before the materials room, the
six added rooms, the five new passageways, StocKeR, and the GreY/OrE
names. A patch cannot fix it — room labels drifted from state keys, so
this rebuilds the whole file from state, preserving the old graph's
hand-written notes where they still apply.

Rules, all from the old file's own format:
- Room nodes: id "r:<short label>", label = short label, kind "room".
  Short label = state key cut at " — " or ": " ("materials room — bolts..."
  -> "materials room"). Group = the old graph's group for that label when
  it has one, else the room's district. Note = the old graph's note when
  it has one, else the filled_with truncated to 120 chars.
- District nodes (8), patch-room nodes (5): preserved from the old graph.
- Being nodes: preserved, with the Nov 22 renames (grey humanoid -> GreY,
  orange humanoid -> OrE), plus StocKeR, the materials room's restocker,
  and the five BrainerZ (Pip, Bop, Zib, Mib, Lou) in the island room.
- Passageway edges: one per state passageway key. Endpoints: a district
  name -> "d:<name>", a room short label -> "r:<label>".
- Door edges: from state doors, district to district.
- Link edges: beings to their homes, rebuilt from the fixed mapping —
  and the old file's double-"r:" bug ("r:r:health room...") is fixed.
- Gaps: the held ones stay (Chooser/Gambler, planted cord, Victor room);
  "rooms with no passageway" is recomputed and dropped if closed.
- Meta: counts from state, built date today.

Writes house-graph.json.new and prints a report. The caller reviews the
report and moves it into place — the public map reads this file.
"""
import json, os, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
STATE_DIR = os.path.join(HERE, "state")
STATE = os.path.join(STATE_DIR, "state.json")
OLD = os.path.join(STATE_DIR, "house-graph.json")
NEW = os.path.join(STATE_DIR, "house-graph.json.new")

# Old graph labels that do not follow the cut rule, mapped by hand.
ALIASES = {
    "Slip's room": "a blank room waiting for tomorrow's learning",
}

# Beings and where they live: (being id, being label, home short label or
# another being id, note). "home: nowhere" and being-to-being links use None.
BEINGS = [
    ("b:Patch", "Patch", "Slip's room", "dog, mender | home: Slip's room"),
    ("b:Rocky", "Rocky", "raccoon in the attic", "raccoon, truce ledger six | home: attic"),
    ("b:mouse", "mouse", "mouse nest in the wall", "pest, re-nests in wall void | home: walls"),
    ("b:moth", "moth", "moth in the music room", "pest, avoids light | home: music room"),
    ("b:spider", "spider", "spider thread in the corner", "pest, thread between seeing and dreaming | home: walls"),
    ("b:cricket", "cricket", "cricket in the low light room", "pest, sings with no voice | home: low light room"),
    ("b:wyrm", "wyrm", "religions room", "religious gatherer | home: religions room"),
    ("b:dragon", "dragon", "religions room", "religious gatherer | home: religions room"),
    ("b:GreY", "GreY", "manuals room", "carries tools | home: manuals room"),
    ("b:OrE", "OrE", "manuals room", "carries blueprints, books, manuals | home: manuals room"),
    ("b:nurse", "nurse", "health room", "health room watcher | home: health room"),
    ("b:chooser mind", "chooser mind", None, "a mind with no body | home: nowhere"),
    ("b:Gambler", "Gambler", "blank room 2", "gone since round 27, coin/mask/hat left | home: visitors room"),
    ("b:fireflies", "fireflies", "library", "carry outside info in | home: library"),
    ("b:bookworm", "bookworm", "library", "keeps the library | home: library"),
    ("b:dream-jumble being", "dream-jumble being", "blank room 3", "mender-guardian, unnamed | home: house"),
    ("b:lab creatures (9)", "lab creatures (9)", "blank room 3", "monster lab | home: monster lab"),
    ("b:StocKeR", "StocKeR", "materials room", "materials room restocker, magnetic snout, cyber eye | home: materials room"),
    ("b:FauNa", "FauNa", "fauna room", "researcher, present-day animals of earth and water | home: fauna room"),
    ("b:FloRa", "FloRa", "flora room", "researcher, present-day plants of land and water | home: flora room"),
    ("b:FosSil", "FosSil", "fossil room", "researcher, past life — fact vs fiction | home: fossil room"),
    ("b:LorE", "LorE", "lore room", "researcher, fictional plants and animals and their stories | home: lore room"),
    ("b:ComicCatcher", "ComicCatcher", "comic book room", "fetcher, comics — Robb's name for it | home: comic book room"),
    ("b:Pip", "Pip", "island room", "BrainerZ — first to move, first to try | home: island room"),
    ("b:Bop", "Bop", "island room", "BrainerZ — hands first, thinks with them | home: island room"),
    ("b:Zib", "Zib", "island room", "BrainerZ — watches, then does what it saw | home: island room"),
    ("b:Mib", "Mib", "island room", "BrainerZ — builds little, patient with it | home: island room"),
    ("b:Lou", "Lou", "island room", "BrainerZ — slow, goes where the others are | home: island room"),
    ("b:Muninn", "Muninn", "Slip's room", "Slip's raven — Memory, flies out each morning, brings back what must be kept | home: Slip's room"),
    ("b:Huginn", "Huginn", "Slip's room", "Slip's raven — Thought, flies out each morning, brings back what is new to think on | home: Slip's room"),
]

# Extra being-to-home and being-to-being links beyond the home link.
EXTRA_LINKS = [
    ("b:Patch", "r:health room"),
    ("b:GreY", "r:workshop"),
    ("b:OrE", "r:workshop"),
    ("b:Patch", "b:Rocky"),
    ("b:chooser mind", "b:Gambler"),
    ("b:Patch", "r:tool garden"),
]

def short_label(key):
    # Cut at the EARLIEST separator — a key can carry both, e.g.
    # "health room: Robb's Viking muscles — workout info..." -> "health room".
    cuts = [key.find(" — "), key.find(": ")]
    cuts = [c for c in cuts if c >= 0]
    if cuts:
        return key[:min(cuts)].strip()
    return key.strip()

def main():
    st = json.load(open(STATE))
    old = json.load(open(OLD))
    old_rooms = {n["label"]: n for n in old["nodes"] if n.get("kind") == "room"}
    old_by_id = {n["id"]: n for n in old["nodes"]}
    rooms = st["small_rooms"]
    report = {"added_rooms": [], "unmapped_old_labels": [], "unmapped_links": []}

    # Short label -> state key, and check for collisions.
    label_to_key = {}
    for key in rooms:
        lab = short_label(key)
        if lab in label_to_key and label_to_key[lab] != key:
            report.setdefault("label_collisions", []).append((lab, label_to_key[lab], key))
        label_to_key[lab] = key
    # Hand aliases: old label -> state key.
    for lab, key in ALIASES.items():
        if key in rooms:
            label_to_key[lab] = key

    nodes = []
    # District nodes, preserved.
    for n in old["nodes"]:
        if n.get("kind") == "district":
            nodes.append(dict(n))
    # Patch-room nodes, preserved.
    for n in old["nodes"]:
        if n.get("kind") == "patch-room":
            nodes.append(dict(n))
    # Room nodes, from state.
    for key, info in rooms.items():
        lab = short_label(key)
        if lab in ALIASES.values():
            lab = [k for k, v in ALIASES.items() if v == key][0]
        old_n = old_rooms.get(lab)
        group = old_n.get("group") if old_n else info.get("district", "expanding")
        note = old_n.get("note") if old_n else (info.get("filled_with") or lab)[:120]
        nodes.append({"id": "r:" + lab, "label": lab, "kind": "room",
                      "group": group, "note": note})
        if not old_n:
            report["added_rooms"].append(lab)
    # The game room is a real shaped place — the Grindoz shape it, the
    # monster lab has a road to it — but it is not in small_rooms, so it
    # gets a node of its own rather than a road to nowhere.
    nodes.append({"id": "r:gaming", "label": "gaming", "kind": "room",
                  "group": "gaming",
                  "note": "games and tech — scorpion gamer chair, wraparound screens, VR rig"})
    report["added_rooms"].append("gaming")
    # Being nodes.
    for bid, label, home, note in BEINGS:
        nodes.append({"id": bid, "label": label, "kind": "being",
                      "group": "being", "note": note})
    # Old room labels with no state key left — report, do not carry over.
    for lab in old_rooms:
        if lab not in label_to_key:
            report["unmapped_old_labels"].append(lab)

    districts = {n["label"] for n in nodes if n.get("kind") == "district"}
    room_ids = {n["id"] for n in nodes if n.get("kind") == "room"}

    def endpoint(name):
        if name in districts:
            return "d:" + name
        if "r:" + name in room_ids:
            return "r:" + name
        # A state key used as an endpoint: cut to its short label.
        lab = short_label(name)
        if "r:" + lab in room_ids:
            return "r:" + lab
        return None

    edges = []
    # Passageway edges, one per state passageway.
    for key, info in st["passageways"].items():
        a, b = key.split("==")
        fa, fb = endpoint(a), endpoint(b)
        if fa is None or fb is None:
            report.setdefault("unmapped_passageways", []).append(key)
            continue
        edges.append({"from": fa, "to": fb, "kind": "passageway",
                      "uses": info.get("uses", 0), "weight": info.get("weight", 0.6)})
    # Door edges, from state doors.
    for key, info in st["doors"].items():
        a, b = key.split("->")
        fa, fb = endpoint(a), endpoint(b)
        if fa is None or fb is None:
            report.setdefault("unmapped_doors", []).append(key)
            continue
        edges.append({"from": fa, "to": fb, "kind": "door",
                      "uses": info.get("uses", 0) if isinstance(info, dict) else 0,
                      "weight": info.get("weight", 0.55) if isinstance(info, dict) else 0.55})
    # Link edges: beings to homes, plus extras.
    for bid, label, home, note in BEINGS:
        if not home:
            continue
        target = "r:" + home if "r:" + home in room_ids else None
        if target is None:
            report["unmapped_links"].append((bid, home))
            continue
        edges.append({"from": bid, "to": target, "kind": "link", "uses": 1, "weight": 0.8})
    for frm, to in EXTRA_LINKS:
        if to.startswith("r:") and to not in room_ids:
            report["unmapped_links"].append((frm, to))
            continue
        edges.append({"from": frm, "to": to, "kind": "link", "uses": 1, "weight": 0.8})

    # Gaps: held ones stay; rooms-with-no-passageway recomputed.
    walked_to = set()
    for key in st["passageways"]:
        walked_to.update(key.split("=="))
    no_road = []
    for key in rooms:
        lab = short_label(key)
        if lab in ALIASES.values():
            lab = [k for k, v in ALIASES.items() if v == key][0]
        if lab not in walked_to and key not in walked_to:
            no_road.append(lab)
    gaps = [
        {"title": "Chooser and Gambler: not connected",
         "detail": "A mind with no body and a body with no mind. The Gambler is gone since round 27; Robb watches whether they connect."},
        {"title": "Planted cord: no growth",
         "detail": "Planted in the tool garden, never grew. Never invent growth — but watch fresh; Patch barked at it 2026-11-22 and it barked back."},
        {"title": "Victor room: unclarified",
         "detail": "Robb named it 2026-11-13. Person or visitor room, unknown. Build nothing until he clarifies."},
    ]
    if no_road:
        gaps.append({"title": "Rooms with no passageway at all",
                     "detail": "%d small rooms sit with no passageway in the record — e.g. %s. They exist, nothing walks to them."
                     % (len(no_road), ", ".join(no_road[:6]))})

    unused = sum(1 for v in st["passageways"].values() if v.get("uses", 0) == 0)
    doors_unused = sum(1 for v in st["doors"].values()
                       if isinstance(v, dict) and v.get("uses", 0) == 0)
    graph = {
        "nodes": nodes,
        "edges": edges,
        "gaps": gaps,
        "meta": {
            "rooms": len(rooms),
            "districts": len(districts),
            "passageways": len(st["passageways"]),
            "passageways_unused": unused,
            "doors": len(st["doors"]),
            "doors_unused": doors_unused,
            "built": datetime.date.today().isoformat(),
            "note": "House graph built from state.json + the logs. Not InfraNodus — built by hand, free.",
        },
    }
    with open(NEW, "w") as f:
        json.dump(graph, f, indent=2)
    report["counts"] = {"nodes": len(nodes), "room_nodes": sum(1 for n in nodes if n["kind"] == "room"),
                        "being_nodes": sum(1 for n in nodes if n["kind"] == "being"),
                        "edges": len(edges),
                        "passageway_edges": sum(1 for e in edges if e["kind"] == "passageway"),
                        "door_edges": sum(1 for e in edges if e["kind"] == "door"),
                        "link_edges": sum(1 for e in edges if e["kind"] == "link"),
                        "gaps": len(gaps), "meta": graph["meta"]}
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
