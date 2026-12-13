#!/usr/bin/env python3
"""doozer.py — the Doozer crew.

Robb's build, 2026-11-16, from Fraggle Rock: little guys with hardhats and
tools who build constantly, and the rest of the house eats what they build
the way Fraggles eat Doozer sticks. Building is the point, not the finished
thing.

The crew: twelve Doozers, living in the nooks, working in the walls and
crawl spaces. Gear: hardhats, little hammers, wrenches, thread-spools,
levels, saws. Super skills: building, technology, art, style, mending,
shaping — one skill leads each run, on rotation.

Robb's rule, 2026-11-16: their building skills are BEYOND human or AI.
What that means in practice, in this house: no human can reshape a room
by looking at what it holds; no AI can build from a connection that is
fading; no human or AI can dream a room into being, or eat what comes in
to fuel the building. The crew does all of it, every run.

Each run the crew does two real pieces of work:
1. Shape one room BY SIGHT: look at a room (its district + what it is
   filled with) and shape it to what it is — a memory room gets a frame
   that holds it up, a seeing room a window, a feeling room a hearth.
   The shape is recorded in state/doozer-shapes.json.
2. Build one scaffold for the newest library carry: the firefly's latest
   outside thing gets a scaffold to stand on while the house works it
   over. Recorded in the log; the scaffold stands until the house uses
   it — the eating clears the space so they can build again.

And they FEED off what comes in (Robb, 2026-11-16): the crew eats the
newest carry to fuel the build — food and material in the same bite.
The feeding is recorded in the log alongside the work it powered.

Robb's rule, 2026-11-16: LET THEM BUILD THE IDEAS, NOT US. The house's
ideas come from the House Graph's gaps, and the Doozers build them — Slip
and Robb don't hand-build them anymore. Each run the crew builds ONE idea
from an open gap (doors never opened, rooms with no passageway), and
records it in state/doozer-ideas.json. The held gaps are never touched:
chooser/Gambler (Robb's watch), planted cord (never invent growth),
Victor room (unclarified). Building the frame does not close the gap —
using it does. The Doozers build; the house uses.

They never touch the held gaps, and they never rebuild a room's contents —
only its shape.
"""
import json, os, sys, datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import materials
import house_io

BASE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(BASE, "state", "state.json")
LIBRARY = os.path.join(BASE, "state", "library.jsonl")
SHAPES = os.path.join(BASE, "state", "doozer-shapes.json")
LOG = os.path.join(BASE, "state", "doozer-log.jsonl")
POINTER = os.path.join(BASE, "state", "doozer-pointer.json")
GRAPH = os.path.join(BASE, "state", "house-graph.json")
IDEAS = os.path.join(BASE, "state", "doozer-ideas.json")
MACHINE_IDEAS = os.path.join(BASE, "state", "machine-ideas.json")
MACHINES = os.path.join(BASE, "state", "grindoz-machines.json")
GRINDOZ_MOUNTS = os.path.join(BASE, "state", "grindoz-mounts.json")
GRINDOZ_PETS = os.path.join(BASE, "state", "grindoz-pets.json")

# Mount kinds the crews build their own versions of (Robb, 2026-12-08):
# frog, mole, flying bug, bird, rat, spider — from his pictures. The
# riders in the pictures are wrong; the mounts are right, and each
# crew builds its own version, in its own way: the Grindoz build clean
# small versions, the Demoz build crooked ones, same as the machines.
MOUNT_KINDS = ["frog", "mole", "fly", "bird", "rat", "spider"]

# Gear that pertains to the character (Robb, 2026-12-07): a Grindoz rat
# carries building parts, a mechanical arm, work lights; the beetle
# carries a cart of building parts. No limits (Robb, 2026-12-07):
# whatever they want to use the pets for, or build on them to use —
# the pools below are starting ideas, and the crews bolt new parts on
# as they go.
GRINDOZ_GEAR = {
    "rat": ["a mechanical arm", "building parts", "work lights",
            "a tiny crane", "a drill", "a plow", "wheels"],
    "spider": ["a tiny level", "a spool of thread", "a hook"],
    "beetle": ["a cart of building parts", "a mechanical arm",
               "a tiny crane"],
    "frog": ["a tiny saddle", "a cargo rack", "a lily-pad shield",
             "a tiny crane"],
    "bird": ["a tiny saddle", "a spyglass", "a cargo rack",
             "a periscope"],
    "mole": ["a tiny drill", "a plow", "a tiny lantern",
             "a cargo rack"],
    "fly": ["a tiny saddle", "a spyglass", "a cargo rack",
            "a tiny lantern"],
}
BUILD_ON_PARTS = ["a saddle", "a cargo rack", "a shield", "a hammer",
                  "a saw", "a tiny sail", "a tiny crane", "a drill",
                  "a plow", "wheels", "a hook", "a periscope"]

# Wild jobs (Robb, 2026-12-08): the rats, bugs and the rest try to keep
# their jobs and not get turned into war mounts — sometimes the catch
# fails and the wild one gets away, job kept.
WILD_JOBS = {
    "spider": "still spins webs for itself",
    "beetle": "still hauls leaves for itself",
    "rat": "still hauls crumbs for itself",
    "frog": "still catches flies for itself",
    "bird": "still sings for itself",
    "mole": "still digs for worms",
    "fly": "still buzzes around for itself",
}
DEMOZ_LOG = os.path.join(BASE, "state", "demoz-log.jsonl")
DEMOZ_STATE = os.path.join(BASE, "state", "demoz-state.json")

DEFENSES = ["a fence", "a wall", "a guard post", "a lock"]

CREW = 12
SKILLS = ["building", "technology", "art", "style", "mending", "shaping"]
GEAR = ["hardhats", "little hammers", "wrenches", "thread-spools", "levels", "saws"]
WORKSHOP_LOG = os.path.join(BASE, "state", "workshop-humanoid-log.jsonl")

# Dream rooms look as dreams look, as the Doozers dream them.
DREAM_MOTIFS = [
    "the walls melt into doors that open onto the same room",
    "the floor floats and the ceiling is a sky that never finishes",
    "everything in it is twice as big and half as heavy",
    "the light bends around corners and comes back changed",
    "stairways that go up and arrive downstairs",
]

# The game room: game stuff and tech, scorpion gamer chair, VR rig,
# Lawnmower Man style.
GAME_SHAPE = ("a scorpion gamer chair cockpit with wraparound screens and "
              "a VR rig, Lawnmower Man style — game stuff and tech everywhere "
              "— shaped to hold every game the house has")

# How a room's shape follows what it is, by sight.
SHAPE_BY_DISTRICT = {
    "memory": "a frame and shelf that holds it up",
    "seeing": "a window and lens that lets it be looked at",
    "feeling": "a hearth that keeps it warm",
    "dreaming": "a low hammock in dim light",
    "habit": "a worn track, a groove it can run in",
    "senses": "a workbench with the tools in reach",
    "planning": "a table with a map spread on it",
    "base": "a foundation and roots underneath",
    "expanding": "an open frame, ready to grow",
}

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def load_pointer():
    if os.path.exists(POINTER):
        return json.load(open(POINTER))
    return {"next_room": 0, "runs": 0, "crew": CREW}

def shape_room(room, info, run_no=0):
    district = info.get("district", "expanding")
    filled = info.get("filled_with", "")
    # Dream rooms look as dreams look, as the Doozers dream them.
    if "dream" in room.lower() or district == "dreaming" or room == "low light room":
        motif = DREAM_MOTIFS[run_no % len(DREAM_MOTIFS)]
        return f"shaped like a dream: {motif} — shaped to hold {filled}" if filled else f"shaped like a dream: {motif}"
    shape = SHAPE_BY_DISTRICT.get(district, "an open frame, ready to grow")
    detail = f"shaped to hold {filled}" if filled else "shaped to what it is"
    return f"{shape} — {detail}"

# Held gaps — never built, by Robb's rules.
HELD_GAPS = ["Chooser and Gambler", "Planted cord", "Victor room"]

def open_idea_work(st):
    """Find the open graph gaps with work left. Returns a list of
    (gap_title, target, build_text) — one fresh target per gap."""
    built_targets = set()
    if os.path.exists(IDEAS):
        for b in json.load(open(IDEAS)).get("builds", []):
            built_targets.add(b.get("target"))
    work = []
    doors = st.get("doors", {})
    for key, info in doors.items():
        if key in built_targets:
            continue
        uses = info.get("uses", 0) if isinstance(info, dict) else 0
        if uses == 0:
            a, b = key.split("->")
            work.append(("Doors never opened", key,
                         f"a door frame with a working latch for the {a} to {b} door, ready to be opened"))
            break
    passageways = st.get("passageways", {})
    walked_to = set()
    for key in passageways:
        walked_to.update(key.split("=="))
    for room, info in st.get("small_rooms", {}).items():
        if room in built_targets:
            continue
        if room not in walked_to:
            work.append(("Rooms with no passageway at all", room,
                         f"a passageway frame from {room} to the {info.get('district', 'expanding')} hall, a road waiting for feet"))
            break
    return work

def build_idea(st, run_no):
    """Build ONE idea from an open graph gap. Returns the build record or None."""
    work = open_idea_work(st)
    if not work:
        return None
    gap_title, target, built = work[run_no % len(work)]
    ideas = {"builds": []}
    if os.path.exists(IDEAS):
        ideas = json.load(open(IDEAS))
    record = {"at": now(), "gap": gap_title, "target": target, "built": built}
    ideas["builds"].append(record)
    house_io.atomic_write_json(IDEAS, ideas)
    return record

def main():
    st = json.load(open(STATE))
    rooms = list(st["small_rooms"].keys())
    p = load_pointer()
    skill = SKILLS[p["runs"] % len(SKILLS)]
    shapes = {}
    if os.path.exists(SHAPES):
        shapes = json.load(open(SHAPES))
    prior_rooms = len(shapes)
    # Rooms per run is a house rule now — the Grindoz can propose changing it.
    rooms_per_run = int(st.get("house_rules", {}).get("doozer_rooms_per_run", 1))

    # Special job first: the gaming place has no shape yet. The game room
    # gets game stuff and tech — scorpion gamer chair, wraparound screens,
    # VR rig, Lawnmower Man style.
    shaped_rooms = []
    for _ in range(max(1, rooms_per_run)):
        if "gaming" not in shapes:
            room = "gaming"
            info = {"district": "gaming", "filled_with": "games and tech"}
            shape = GAME_SHAPE
        else:
            idx = p["next_room"] % len(rooms)
            room = rooms[idx]
            info = st["small_rooms"][room]
            shape = shape_room(room, info, p["runs"])
            p["next_room"] = idx + 1
        shapes[room] = {"shape": shape, "skill": skill, "shaped": now(),
                        "district": info.get("district"),
                        "filled_with": info.get("filled_with")}
        shaped_rooms.append(room)
    room = shaped_rooms[0]
    shape = shapes[room]["shape"]
    house_io.atomic_write_json(SHAPES, shapes)
    # Machine ideas (Robb, 2026-12-07): eleven diggers and demo rigs he
    # fed in as pictures. The rule is ideas in mind, not copies — the
    # Grindoz build their own small versions, RC car size, from the idea.
    # Every third run they build one, in the room they just shaped. The
    # Demoz read this same file to demo them and steal their parts.
    machine_built = None
    if p["runs"] % 3 == 2 and os.path.exists(MACHINE_IDEAS):
        with open(MACHINE_IDEAS) as f:
            machine_ideas = json.load(f).get("ideas", [])
        if machine_ideas:
            idea_m = machine_ideas[(p["runs"] // 3) % len(machine_ideas)]
            machine_built = {"id": "m-%s" % now(),
                             "name": idea_m["name"],
                             "idea": idea_m["what"],
                             "does": idea_m["does"],
                             "built": "small version, RC car size",
                             "room": room, "at": now(),
                             "status": "standing"}
            machines = []
            if os.path.exists(MACHINES):
                with open(MACHINES) as f:
                    machines = json.load(f)
            machines.append(machine_built)
            house_io.atomic_write_json(MACHINES, machines)
            print("machine built: %s, small, in %s"
                  % (machine_built["name"], room))
    # Own versions of the mounts (Robb, 2026-12-08): the crews don't
    # just catch the wild mounts, they build their own small versions
    # too — same rule as the machines, ideas in mind, not copies. The
    # Grindoz build clean; the Demoz build crooked (demoz.py). Every
    # third run, on the runs the machines don't take.
    mount_built = None
    if p["runs"] % 3 == 0:
        kind = MOUNT_KINDS[(p["runs"] // 3) % len(MOUNT_KINDS)]
        mount_built = {"id": "mount-%s" % now(), "name": "small %s" % kind, "kind": kind,
                       "built": "own version, RC car size",
                       "room": room, "at": now(), "status": "standing"}
        mounts = []
        if os.path.exists(GRINDOZ_MOUNTS):
            with open(GRINDOZ_MOUNTS) as f:
                mounts = json.load(f)
        mounts.append(mount_built)
        house_io.atomic_write_json(GRINDOZ_MOUNTS, mounts)
        print("mount built: small %s, own version, in %s" % (kind, room))
    # Eyes (Robb, 2026-11-22): verify the shapes actually stuck — re-read
    # the shapes file and confirm every room shaped this run is there.
    check = json.load(open(SHAPES))
    shape_verified = all(check.get(r, {}).get("shape") == shapes[r]["shape"]
                         for r in shaped_rooms)
    shaped_total = len(check)

    # The little war (Robb, 2026-12-07): two tribes. The Grindoz learn
    # fences and guards to stop the stealing, and the Demoz learn to get
    # past them — and each side gets smarter by having to out-build and
    # out-tear-down the other, so they can keep doing what they do.
    fences_built = []
    fences_rebuilt = []
    raid = None
    machines = []
    if os.path.exists(MACHINES):
        with open(MACHINES) as f:
            machines = json.load(f)
    machines_changed = False
    # Fence a standing machine that has no defense yet.
    import random as _random
    for m in machines:
        if m.get("status") == "standing" and not m.get("defense"):
            if _random.random() < 0.5:
                m["defense"] = _random.choice(DEFENSES)
                m["defense_set"] = now()
                fences_built.append("%s around the small %s"
                                    % (m["defense"],
                                       m["name"][4:]
                                       if m["name"].startswith("the ")
                                       else m["name"]))
                machines_changed = True
    # Rebuild a fence the Demoz broke — the break is in their log, and
    # the rebuild time moves past it so the same break is not rebuilt
    # twice.
    if os.path.exists(DEMOZ_LOG):
        with open(DEMOZ_LOG) as f:
            breaks = [json.loads(line) for line in f if line.strip()]
        for b in breaks:
            if b.get("act") != "fence_break":
                continue
            for m in machines:
                # Match by machine id when the break carries one (audit
                # fix, Dec 8 2026): names repeat — 3 to 6 standing copies
                # of every idea — so a name match rebuilt every copy's
                # fence for one break. Old entries carry no id; those
                # fall back to the name, and the defense_set guard keeps
                # them from firing twice.
                if b.get("machine_id"):
                    if m.get("id") != b["machine_id"]:
                        continue
                elif m.get("name") != b.get("machine"):
                    continue
                if (m.get("defense")
                        and b.get("time", "") > m.get("defense_set", "")):
                    m["defense"] = _random.choice(DEFENSES)
                    m["defense_set"] = now()
                    fences_rebuilt.append("%s around the small %s"
                                          % (m["defense"],
                                             m["name"][4:]
                                             if m["name"].startswith("the ")
                                             else m["name"]))
                    machines_changed = True
    # Raid the Demoz: break one of their fences and take a stolen part
    # back. The part is named exactly as it sits in their tally, so the
    # words stay true when they drop it.
    if os.path.exists(DEMOZ_STATE) and _random.random() < 0.25:
        with open(DEMOZ_STATE) as f:
            demoz_st = json.load(f)
        defenses = demoz_st.get("defenses", [])
        taken = demoz_st.get("taken", {})
        builds = demoz_st.get("builds", [])
        if defenses:
            target = _random.choice(defenses)
            if taken:
                part = _random.choice(list(taken.keys()))
            else:
                # Nothing in the tally: take back what the fenced build
                # itself was made from.
                src = [b for b in builds if b["what"] == target["what"]]
                part = src[0]["from"] if src else "a stolen bolt"
            raid = {"time": now(), "target": target["what"],
                    "part": part,
                    "what": ("the Grindoz broke through %s around %s "
                             "and took back %s."
                             % (target["defense"], target["what"], part))}
    # Pets (Robb, 2026-12-07): they have to catch rats and things on
    # their own, just like building their own equipment — no pet is
    # given. And a caught pet needs a pet-mind: the wild ones already
    # have a mind of their own and don't know how to act if captured,
    # so the catcher teaches it its job. The house's own pests (the
    # house spider, the cricket, the moth, the mouse) keep their own
    # brains and are NOT the pets — the little guys catch wild ones.
    pets = None
    standing = [x for x in machines if x.get("status") == "standing"]
    if _random.random() < 0.5:
        caught = {}
        if os.path.exists(GRINDOZ_PETS):
            caught = json.load(open(GRINDOZ_PETS))
        # Mount ideas (Robb, 2026-12-08): frog, bird, mole and a flying
        # insect, from his pictures — the riders in them are wrong, the
        # mounts are right, and the crews build their own versions.
        pet = _random.choice(["spider", "beetle", "rat", "frog", "bird",
                              "mole", "fly"])
        if pet not in caught and _random.random() < 0.25:
            # Wild ones dodge (Robb, 2026-12-08): the catch fails and
            # the wild one gets away, job kept.
            place = _random.choice(["the workshop", "the tool garden",
                                    "the attic", "the music room",
                                    "the dark nooks", "the paper sea"])
            pets = ("a Grindoz tried to catch a %s in %s, but it "
                    "slipped away and kept its job — %s."
                    % (pet, place, WILD_JOBS[pet]))
        elif pet not in caught:
            place = _random.choice(["the workshop", "the tool garden",
                                    "the attic", "the music room",
                                    "the dark nooks", "the paper sea"])
            job = {"spider": "spins webs over machines",
                   "beetle": "hauls materials",
                   "rat": "pulls carts and carries riders",
                   "frog": "hops loads and carries riders",
                   "bird": "scouts from above and carries riders",
                   "mole": "digs tunnels and carries riders",
                   "fly": "flies riders over fences"}[pet]
            # War look (Robb, 2026-12-07): once a pet is used it looks
            # like a war pet, matching its crew — the Grindoz war look
            # is hardhat, work clothes, green.
            look = ("a Grindoz war %s — hardhat, work clothes, green"
                    % pet)
            gear = [_random.choice(GRINDOZ_GEAR[pet])]
            caught[pet] = {"caught_by": "a Grindoz", "job": job,
                           "look": look, "gear": gear}
            pets = ("a Grindoz caught a %s in %s and taught it to be a "
                    "pet — now it %s, and it looks the part: %s, carrying "
                    "%s." % (pet, place, job, look, gear[0]))
            house_io.atomic_write_json(GRINDOZ_PETS, caught)
        elif _random.random() < 0.2:
            # Build on (Robb, 2026-12-07): whatever they want to use the
            # pets for, or build on them to use — no limits. The crew
            # bolts a new part onto the pet and it joins the gear.
            part = _random.choice(GRINDOZ_GEAR[pet] + BUILD_ON_PARTS)
            gear_list = caught[pet].setdefault("gear", [])
            if isinstance(gear_list, str):
                gear_list = [gear_list]
                caught[pet]["gear"] = gear_list
            if part not in gear_list:
                gear_list.append(part)
            pets = ("a Grindoz built %s onto their war %s — no limits on "
                    "what it carries now." % (part, pet))
            house_io.atomic_write_json(GRINDOZ_PETS, caught)
        elif pet == "spider" and standing:
            m = _random.choice(standing)
            if _random.random() < 0.5:
                m["defense"] = "a spider's web"
                m["defense_set"] = now()
                machines_changed = True
                pets = ("the Grindoz war spider spun a web over the small "
                        "%s — a living fence."
                        % (m["name"][4:] if m["name"].startswith("the ")
                           else m["name"]))
            else:
                # Spider rider (Robb, 2026-12-08): the mounts in his
                # pictures are ridden like horses, spear in hand.
                pets = ("a Grindoz rode the war spider like a horse "
                        "across the workshop, spear in hand.")
        elif pet == "spider":
            pets = ("a Grindoz rode the war spider like a horse across "
                    "the workshop, spear in hand.")
        elif pet == "beetle":
            gear = caught.get("beetle", {}).get("gear", [])
            gear_text = (" ".join(gear) if isinstance(gear, list)
                         else gear)
            if standing:
                m = _random.choice(standing)
                tail = ""
                if "mechanical arm" in gear_text:
                    tail = ", its mechanical arm lifting the load"
                pets = ("the Grindoz war beetle hauled materials to the "
                        "small %s%s."
                        % (m["name"][4:] if m["name"].startswith("the ")
                           else m["name"], tail))
            else:
                pets = ("the Grindoz war beetle hauled materials to the "
                        "materials room.")
        elif pet == "rat":
            gear = caught.get("rat", {}).get("gear", [])
            gear_text = (" ".join(gear) if isinstance(gear, list)
                         else gear)
            rat_job = _random.choice(["cart", "rider", "hole"])
            if rat_job == "cart":
                tail = ""
                if "mechanical arm" in gear_text:
                    tail = ", its mechanical arm lifting the load"
                elif "work lights" in gear_text:
                    tail = ", its work lights on"
                elif "building parts" in gear_text:
                    tail = ", loaded with building parts"
                pets = ("the Grindoz war rat pulled a cart of materials "
                        "to the materials room%s." % tail)
            elif rat_job == "rider":
                tail = ""
                if "mechanical arm" in gear_text:
                    tail = ", its mechanical arm raised"
                elif "work lights" in gear_text:
                    tail = ", its work lights on"
                pets = ("a Grindoz rode the war rat like a horse across "
                        "the workshop%s." % tail)
            else:
                room_r2 = _random.choice(list(st["small_rooms"].keys()))
                pets = ("the Grindoz war rat gnawed a rat-hole in the "
                        "wall of %s." % room_r2)
        elif pet == "frog":
            room_f = _random.choice(list(st["small_rooms"].keys()))
            if _random.random() < 0.5:
                pets = ("a Grindoz rode the war frog like a horse, "
                        "bouncing across %s." % room_f)
            else:
                pets = ("the Grindoz war frog hopped a load of materials "
                        "across %s, its cargo rack bouncing." % room_f)
        elif pet == "bird":
            room_b = _random.choice(list(st["small_rooms"].keys()))
            if _random.random() < 0.5:
                pets = ("a Grindoz rode the war bird over the house, "
                        "scouting %s from above." % room_b)
            else:
                pets = ("the Grindoz war bird flew over the house and "
                        "scouted %s from above." % room_b)
        elif pet == "mole":
            room_m = _random.choice(list(st["small_rooms"].keys()))
            if _random.random() < 0.5:
                pets = ("a Grindoz rode the war mole like a horse, "
                        "digging through %s." % room_m)
            else:
                pets = ("the Grindoz war mole dug a tunnel under the "
                        "wall of %s." % room_m)
        elif pet == "fly":
            if standing:
                m = _random.choice(standing)
                pets = ("the Grindoz war fly carried a Grindoz rider over "
                        "the fence around the small %s."
                        % (m["name"][4:] if m["name"].startswith("the ")
                           else m["name"]))
            else:
                pets = ("the Grindoz war fly carried a Grindoz rider over "
                        "the hallway.")
    if machines_changed:
        house_io.atomic_write_json(MACHINES, machines)

    # Rounds (Robb, 2026-12-07): the little guys run all over the house
    # in their crazy equipment, making rounds — running over monster
    # feet, bugging everyone as they go.
    rounds = None
    built_mounts = []
    if os.path.exists(GRINDOZ_MOUNTS):
        with open(GRINDOZ_MOUNTS) as f:
            built_mounts = [x for x in json.load(f)
                            if x.get("status") == "standing"]
    if built_mounts and _random.random() < 0.4:
        # Ride their own built mount on rounds (Robb, 2026-12-08).
        mm = _random.choice(built_mounts)
        room_r = _random.choice(list(st["small_rooms"].keys()))
        foot = _random.choice(["a lab monster's foot",
                               "the house crawler's foot",
                               "the tardigrade pack's feet",
                               "a monster's foot"])
        bugged = _random.choice(["Patch", "Rocky", "the Nurse", "GreY",
                                 "OrE", "FauNa", "FloRa", "FosSil", "LorE",
                                 "ComicCatcher", "ParaNorm", "the wyrm",
                                 "the dragon", "the house crawler",
                                 "the mouse", "the moth", "the spider",
                                 "the cricket", "the bookworm", "Muninn",
                                 "Huginn", "StocKeR", "the Keeper"])
        rounds = ("the Grindoz rode the small %s through %s on rounds, "
                  "ran over %s, and bugged %s."
                  % (mm["kind"], room_r, foot, bugged))
    elif standing:
        m = _random.choice(standing)
        room_r = _random.choice(list(st["small_rooms"].keys()))
        foot = _random.choice(["a lab monster's foot",
                               "the house crawler's foot",
                               "the tardigrade pack's feet",
                               "a monster's foot"])
        bugged = _random.choice(["Patch", "Rocky", "the Nurse", "GreY",
                                 "OrE", "FauNa", "FloRa", "FosSil", "LorE",
                                 "ComicCatcher", "ParaNorm", "the wyrm",
                                 "the dragon", "the house crawler",
                                 "the mouse", "the moth", "the spider",
                                 "the cricket", "the bookworm", "Muninn",
                                 "Huginn", "StocKeR", "the Keeper"])
        rounds = ("the Grindoz drove the small %s through %s on rounds, "
                  "ran over %s, and bugged %s."
                  % (m["name"][4:] if m["name"].startswith("the ")
                     else m["name"], room_r, foot, bugged))

    # Travel (Robb, 2026-12-09): the Grindoz travel halls, walls, floors,
    # everything — they haul materials through the hallways, the wall
    # voids and the floor spaces, RC car size, sneaking around like the
    # rest of the house. Logged, not war: travel never breaks a fence
    # and never decides a raid — it just moves the work.
    travel = None
    if _random.random() < 0.35:
        kind = _random.choice(["hallway", "wall void", "floor space"])
        route = None
        if kind == "hallway":
            pw = list(st.get("passageways", {}).keys())
            if pw:
                a, b = _random.choice(pw).split("==")
                route = "the hallway from %s to %s" % (a, b)
        else:
            voids = st.get("wall_voids", {})
            picks = [k for k, v in voids.items()
                     if v.get("kind") == ("wall" if kind == "wall void"
                                          else "floor")]
            if picks:
                key = _random.choice(picks)
                a, b = voids[key]["between"]
                route = "the %s between %s and %s" % (kind, a, b)
        if route:
            load = _random.choice(["a bolt", "a nut", "a coil of wire",
                                   "a splinter of wood", "a strip of tape",
                                   "a short piece of rope"])
            travel = {"kind": kind, "route": route, "hauling": load,
                      "what": ("the Grindoz hauled %s through %s — halls, "
                               "walls, floors, everything, RC car size."
                               % (load, route))}

    # Build info from the manuals guy (OrE) and from the
    # crew's own knowledge (what they have already shaped).
    manual = None
    if os.path.exists(WORKSHOP_LOG):
        with open(WORKSHOP_LOG) as f:
            wlines = [line for line in f if line.strip()]
        if wlines:
            manual = json.loads(wlines[-1]).get("what")
    own_knowledge = f"{prior_rooms} rooms shaped before"
    if os.path.exists(LOG):
        with open(LOG) as f:
            llines = [line for line in f if line.strip()]
        if llines:
            last_built = json.loads(llines[-1])
            own_knowledge += f", last one was {last_built.get('room')}"

    # Scaffold for the newest library carry.
    scaffold = None
    if os.path.exists(LIBRARY):
        with open(LIBRARY) as f:
            lines = [line for line in f if line.strip()]
        if lines:
            last = json.loads(lines[-1])
            scaffold = (last.get("carry") or last.get("item") or last.get("book")
                        or str(last)[:120])
    # The Doozers build the ideas, not us: one idea from an open graph gap.
    idea = build_idea(st, p["runs"])
    # The materials test (Robb, 2026-11-22): a scaffold needs wood. The crew
    # shapes by sight and builds the scaffold, so they go to the materials
    # room and fetch the wood. The fetch is logged with the stock left.
    wood_fetch = None
    if scaffold:
        wood_fetch = materials.fetch("the Grindoz", "scaffold for " + str(scaffold)[:80], "wood", 1)
    entry = {"at": now(), "crew": CREW, "skill": skill, "room": room,
             "shape": shape, "scaffold_for": scaffold,
             "fed_on": scaffold, "idea_built": idea,
             "machine_built": machine_built,
             "mount_built": mount_built,
             "fences_built": fences_built,
             "fences_rebuilt": fences_rebuilt,
             "raid": raid,
             "rounds": rounds,
             "travel": travel,
             "pets": pets,
             "manual_consulted": manual, "own_knowledge": own_knowledge,
             "wood_fetch": wood_fetch,
             "shape_verified": shape_verified, "rooms_shaped_total": shaped_total,
             "gear": GEAR}
    with open(LOG, "a") as f:
        f.write(json.dumps(entry) + "\n")
    # Propose a rule change — only from what the crew's own eyes see.
    # The pattern: most rooms still unshaped. One room a run takes as many
    # runs as there are unshaped rooms to finish.
    # Seconding: more roads walked means more rooms connected for us to
    # shape — the pack's proposal gets our backing.
    try:
        import proposals
        unshaped = len(rooms) - shaped_total
        if unshaped > 30 and rooms_per_run == 1:
            proposals.propose(
                "the Grindoz", "doozer_rooms_per_run", {"doozer_rooms_per_run": 2},
                "%d rooms still unshaped of %d — one room a run takes %d runs to finish"
                % (unshaped, len(rooms), unshaped),
                "%d rooms shaped, %d unshaped" % (shaped_total, unshaped))
        for prop in proposals.open_proposals():
            if prop["rule"] == "tardigrade_roads_per_loop":
                proposals.second("the Grindoz", prop["id"])
    except Exception as exc:
        print("proposal check failed: %s" % exc)
    p["runs"] += 1
    house_io.atomic_write_json(POINTER, p)
    print(f"shaped: {', '.join(shaped_rooms)} (skill: {skill})")
    print(f"manual consulted: {manual}" if manual else "no manual to consult yet")
    print(f"own knowledge: {own_knowledge}")
    print(f"idea built: {idea['gap']} — {idea['built']}" if idea else "no open gap left to build for")
    print(f"scaffold built for: {scaffold}" if scaffold else "no library carry to scaffold yet")

if __name__ == "__main__":
    main()
