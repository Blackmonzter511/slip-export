#!/usr/bin/env python3
"""demoz.py — the Demoz, the little war in the house. Robb, 2026-12-07.

Robb: "a great mind never existed without a little chaos."
The Grindoz are tiny builders, always building, always new builds.
So here is the little problem: the same little guys, but meaner
looking, who like to demo things. The Demoz.

Grindoz build. Demoz demo. That is the war, and it is small on
purpose — a little chaos here and there, never the house itself.

What the Demoz do:
- demo a Doozer build — take a piece out of a shaped room or knock
  a build half down (logged only; the Doozers rebuild on their run).
- steal build things — little pieces of builds, tools, cords, wire,
  bolts, nuts, wood, tape, rope, anything used to build.
- take a tool from Rocky from time to time.
- chase Patch around trying to steal out of his bag.

They live in the dark nooks — the nooks nobody looks in — on the
other side from the Doozers. Same size, meaner look: cracked
hardhats, goggles, crowbars, little hammers, grins.

State: state/demoz-state.json (runs, rotation, tally of takings).
Log: state/demoz-log.jsonl (one line per Demoz act).
Atomic writes only (house_io). Local file work, fits the tick.
"""
import json
import os
import random
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state", "demoz-state.json")
LOG = os.path.join(HERE, "state", "demoz-log.jsonl")
SHAPES = os.path.join(HERE, "state", "doozer-shapes.json")
IDEAS = os.path.join(HERE, "state", "doozer-ideas.json")
MACHINE_IDEAS = os.path.join(HERE, "state", "machine-ideas.json")
MACHINES = os.path.join(HERE, "state", "grindoz-machines.json")
DOOZER_LOG = os.path.join(HERE, "state", "doozer-log.jsonl")
WORKSHOP_LOG = os.path.join(HERE, "state", "workshop-humanoid-log.jsonl")
PEST_LOG = os.path.join(HERE, "state", "pest-log.jsonl")
DOG_LOG = os.path.join(os.path.dirname(HERE), "slip-dog", "dog-log.jsonl")

PATCH_BAG = ["a chewed cord from Patch's bag",
             "a small bolt from Patch's bag",
             "a scrap of leather from Patch's bag"]

DEMOZ_DEFENSES = ["a fence of stolen wire", "a wall of stolen boards",
                  "a snare", "a lock made of wire"]
sys.path.insert(0, HERE)
import house_io
import crew_feelings

# the crew — working names, Robb can change them.
DEMOZ = ["Nib", "Crack", "Snip", "Yank", "Rattle", "Gnaw"]

TAKINGS = [
    "a coil of wire from the materials room",
    "a bolt from the workshop",
    "a nut from the materials room",
    "a length of cord from the tool garden",
    "a strip of tape from the materials room",
    "a short piece of rope from the tool garden",
    "a washer from the workbench",
    "a splinter of wood from the materials room",
]

PATCH_CHASES = [
    "chased Patch around the paper sea trying to steal out of his bag",
    "chased Patch down the hallway trying to steal out of his bag",
    "snuck up behind Patch and tugged at his bag",
    "chased Patch around the tool garden trying to steal out of his bag",
]

# What the Demoz build with what they take. They do not hoard — they
# make crooked things out of stolen parts, in the dark nooks. The
# Grindoz build clean things; the Demoz build crooked things out of
# the pieces they stole from the clean things. That is the war.
CROOKED_BUILDS = [
    "a fort in the dark nooks, built of stolen boards and bolts",
    "a little machine that unbuilds — a crank that pulls nails out",
    "a snare of stolen cord, set for the Grindoz",
    "a crooked tower of stolen wire",
    "a nest of everything they took, piled high in the darkest nook",
]


def now():
    return datetime.now(timezone.utc).isoformat()


def load_state():
    if os.path.exists(STATE):
        with open(STATE) as f:
            return json.load(f)
    return {"created": "2026-12-07", "runs": 0, "index": 0,
            "taken": {}, "demoed": []}


def machine_ideas():
    """The twelve machine ideas Robb fed in, Dec 7–8, 2026."""
    try:
        with open(MACHINE_IDEAS) as f:
            return json.load(f).get("ideas", [])
    except Exception:
        return []


def machine_targets():
    """The Grindoz's small machine-versions, standing in the house."""
    try:
        with open(MACHINES) as f:
            return [m for m in json.load(f)
                    if m.get("status") == "standing"]
    except Exception:
        return []


def machine_demo_line(name):
    n = name[4:] if name.startswith("the ") else name
    lines = [
        "took a wheel off the Grindoz's small %s" % n,
        "unbolted a piece off the Grindoz's small %s" % n,
        "knocked the Grindoz's small %s half down" % n,
        "pried a part off the Grindoz's small %s" % n,
    ]
    return random.choice(lines)


def machine_steal_line(name):
    n = name[4:] if name.startswith("the ") else name
    parts = ["a wheel", "a bolt", "a piece of track", "a little arm",
             "a blade", "a hook"]
    return "%s off the Grindoz's small %s" % (random.choice(parts), n)


def short_name(name):
    return name[4:] if name.startswith("the ") else name


# Rounds (Robb, 2026-12-07): the little guys run all over the house in
# their crazy equipment, making rounds — running over monster feet,
# bugging everyone as they go.
ROUNDS_BUGGED = ["Patch", "Rocky", "the Nurse", "GreY", "OrE", "FauNa",
                 "FloRa", "FosSil", "LorE", "ComicCatcher", "ParaNorm",
                 "the wyrm", "the dragon", "the house crawler",
                 "the mouse", "the moth", "the spider", "the cricket",
                 "the bookworm", "Muninn", "Huginn", "Pip", "Bop", "Zib",
                 "Mib", "Lou", "StocKeR", "the Keeper"]
ROUNDS_FEET = ["a lab monster's foot", "the house crawler's foot",
               "the tardigrade pack's feet", "a monster's foot"]


def rounds_rooms():
    """Real house rooms, for the rounds to drive through."""
    try:
        with open(os.path.join(HERE, "state", "state.json")) as f:
            return list(json.load(f).get("small_rooms", {}).keys())
    except Exception:
        return []


def void_routes():
    """Wall voids and floor spaces, from state — the in-between routes
    the mouse travels, and the crews sneak through (Robb, 2026-12-09)."""
    try:
        with open(os.path.join(HERE, "state", "state.json")) as f:
            return list(json.load(f).get("wall_voids", {}).items())
    except Exception:
        return []


def hall_routes():
    """Hallways (passageways), from state."""
    try:
        with open(os.path.join(HERE, "state", "state.json")) as f:
            return list(json.load(f).get("passageways", {}).keys())
    except Exception:
        return []


# Gear that pertains to the character (Robb, 2026-12-07): a Demoz rat
# carries a wrecking ball and lights to see in the dark nooks, a
# Grindoz rat carries building parts and a mechanical arm, and so on.
# No limits (Robb, 2026-12-07): whatever they want to use the pets
# for, or build on them to use — the pools below are starting ideas,
# and the crews bolt new parts on as they go.
DEMOZ_GEAR = {
    "rat": ["a wrecking ball", "lights to see in the dark nooks",
            "a tiny crane", "a drill",
            "a plow", "wheels", "a hook"],
    "spider": ["a spool of stolen wire", "a tiny crowbar", "a hook",
               "a tiny lantern"],
    "bug": ["a tiny lantern", "a stolen flashlight", "a periscope"],
    "frog": ["a tiny crowbar", "a stolen flashlight", "a tiny lantern"],
    "bird": ["a stolen flashlight", "a periscope", "a hook"],
    "mole": ["a tiny crowbar", "a drill", "a tiny lantern"],
    "fly": ["a stolen flashlight", "a periscope", "a hook"],
}

# Wild jobs (Robb, 2026-12-08): the rats, bugs and the rest try to keep
# their jobs and not get turned into war mounts — sometimes the catch
# fails and the wild one gets away, job kept.
WILD_JOBS = {
    "spider": "still spins webs for itself",
    "rat": "still hauls crumbs for itself",
    "bug": "still scouts for itself",
    "frog": "still catches flies for itself",
    "bird": "still sings for itself",
    "mole": "still digs for worms",
    "fly": "still buzzes around for itself",
}
BUILD_ON_PARTS = ["a saddle", "a cargo rack", "a shield", "a hammer",
                  "a saw", "a tiny sail", "a tiny crane", "a drill",
                  "a plow", "wheels", "a hook", "a periscope"]

# Mount kinds the crews build their own versions of (Robb, 2026-12-08):
# frog, mole, flying bug, bird, rat, spider — from his pictures. The
# riders in the pictures are wrong; the mounts are right, and each
# crew builds its own version, in its own way: the Grindoz build clean
# small versions (doozer.py), the Demoz build crooked ones.
MOUNT_KINDS = ["frog", "mole", "fly", "bird", "rat", "spider"]


def rounds_vehicle(st, machines):
    """What the Demoz drive on their rounds: a crooked machine they
    built, or a Grindoz machine they took the run of."""
    crooked = [b["what"] for b in st.get("builds", [])
               if b["what"].startswith("a crooked ")
               and b.get("status") != "broken"]
    if crooked and random.random() < 0.6:
        return random.choice(crooked)
    if machines:
        return "the Grindoz's small %s" % short_name(
            random.choice(machines)["name"])
    return None


def past_fence(who, m):
    """A fenced machine has to be got past first. Returns (ok, note):
    no fence, or broke through, is ok True; the fence holding is False.
    The break is how the Demoz learn; the hold is how the Grindoz do."""
    defense = m.get("defense")
    if not defense:
        return True, ""
    if random.random() < 0.5:
        return False, ("tried to get past %s around the small %s "
                       "and the fence held"
                       % (defense, short_name(m["name"])))
    return True, ("broke through %s around the small %s"
                  % (defense, short_name(m["name"])))


def demo_targets():
    """Real Doozer builds and shaped rooms, for the Demoz to demo."""
    targets = []
    try:
        with open(SHAPES) as f:
            shapes = json.load(f)
        targets += [("shaped room", k) for k in shapes.keys()]
    except Exception:
        pass
    try:
        with open(IDEAS) as f:
            ideas = json.load(f)
        for b in ideas.get("builds", []):
            if isinstance(b, dict):
                name = (b.get("built") or b.get("target") or b.get("idea")
                        or b.get("name") or b.get("gap"))
                if name:
                    targets.append(("build", str(name)[:50]))
            elif isinstance(b, str):
                targets.append(("build", b[:50]))
    except Exception:
        pass
    return targets


def demo_line(kind, name):
    lines = [
        "took a piece out of the %s %s" % (kind, name),
        "knocked the %s %s half down" % (kind, name),
        "unbolted a corner of the %s %s" % (kind, name),
        "pried a board off the %s %s" % (kind, name),
    ]
    return random.choice(lines)


def main():
    st = load_state()
    # The Grindoz raid back: a raid entry in the doozer log breaks one of
    # the Demoz fences and takes a stolen part back. The defense is
    # dropped, the part leaves the tally, and the Demoz rebuild later.
    # The defense being gone means the same raid is never processed twice.
    if os.path.exists(DOOZER_LOG):
        with open(DOOZER_LOG) as f:
            for line in f:
                if not line.strip():
                    continue
                try:
                    e = json.loads(line)
                except Exception:
                    continue
                r = e.get("raid")
                if not r:
                    continue
                for d in list(st.get("defenses", [])):
                    if (d["what"] == r.get("target")
                            and r.get("time", "") > d.get("set", "")):
                        st["defenses"].remove(d)
                        taken = st.get("taken", {})
                        if r.get("part") in taken:
                            taken[r["part"]] -= 1
                            if taken[r["part"]] <= 0:
                                del taken[r["part"]]
                        what = ("the Grindoz broke through %s around %s "
                                "and took back %s — the Demoz will rebuild it."
                                % (d["defense"], d["what"], r.get("part")))
                        feel = crew_feelings.record_result(
                            "Grindoz", "Demoz", str(r.get("part")), what)
                        house_io.append_jsonl(
                            LOG, {"time": now(), "who": "the Demoz",
                                  "act": "raid_lost", "target": d["what"],
                                  "feelings": feel, "what": what})
                        print("demoz: %s" % what)
    # GreY and Rocky take back, same pattern as the raid: their log says
    # they took a part back, the Demoz drop it from the tally and note
    # the loss. The part being gone means the same entry is never
    # processed twice.
    for tb_log, tb_who in ((WORKSHOP_LOG, "GreY"), (PEST_LOG, "Rocky")):
        if not os.path.exists(tb_log):
            continue
        with open(tb_log) as f:
            for line in f:
                if not line.strip():
                    continue
                try:
                    e = json.loads(line)
                except Exception:
                    continue
                tb = e.get("take_back")
                if not tb:
                    continue
                part = tb.get("part")
                who = tb.get("who") or tb_who
                taken = st.get("taken", {})
                if part in taken:
                    taken[part] -= 1
                    if taken[part] <= 0:
                        del taken[part]
                    what = ("%s took back %s from the Demoz nest — "
                            "the Demoz will steal another."
                            % (who, part))
                    feel = crew_feelings.record_result(
                        "Grindoz", "Demoz", str(part), what)
                    house_io.append_jsonl(
                        LOG, {"time": now(), "who": "the Demoz",
                              "act": "take_back_lost", "target": part,
                              "feelings": feel, "what": what})
                    print("demoz: %s" % what)
    # Patch's payback (Robb, 2026-12-08): Patch gets back at the little
    # guys when he can get away from them — chews up something of
    # theirs. Same pattern as the take-backs: his log says he chewed a
    # part, the Demoz drop it from the tally and note the loss.
    if os.path.exists(DOG_LOG):
        with open(DOG_LOG) as f:
            for line in f:
                if not line.strip():
                    continue
                try:
                    e = json.loads(line)
                except Exception:
                    continue
                pb = e.get("payback")
                if not pb:
                    continue
                part = pb.get("part")
                taken = st.get("taken", {})
                if part in taken:
                    taken[part] -= 1
                    if taken[part] <= 0:
                        del taken[part]
                    what = ("Patch chewed up %s right out of the Demoz "
                            "nest — the Demoz will steal another." % part)
                    house_io.append_jsonl(
                        LOG, {"time": now(), "who": "the Demoz",
                              "act": "patch_chew_lost", "target": part,
                              "what": what})
                    print("demoz: %s" % what)
    targets = demo_targets()
    idx = st.get("index", 0)
    pair = [DEMOZ[idx % len(DEMOZ)], DEMOZ[(idx + 1) % len(DEMOZ)]]
    st["index"] = (idx + 2) % len(DEMOZ)
    # If the Demoz have stolen parts, one of them builds a crooked
    # thing out of them instead of going out to steal more.
    taken = st.setdefault("taken", {})
    if taken and random.random() < 0.5:
        who = pair[0]
        part = random.choice(list(taken.keys()))
        # Half the time the crooked build is a crooked version of one of
        # the machine ideas — same idea in mind, built wrong on purpose.
        # And their own versions of the mounts (Robb, 2026-12-08): the
        # Demoz build crooked mounts too, from the same pictures — the
        # riders are wrong, the mounts are right.
        ideas = machine_ideas()
        if ideas and random.random() < 0.5:
            if random.random() < 0.5:
                kind = random.choice(MOUNT_KINDS)
                build = ("a crooked %s, built wrong on purpose" % kind)
            else:
                idea_m = random.choice(ideas)
                nm = idea_m["name"]
                nm = nm[4:] if nm.startswith("the ") else nm
                build = ("a crooked %s, built wrong on purpose" % nm)
        else:
            build = random.choice(CROOKED_BUILDS)
        taken[part] -= 1
        if taken[part] <= 0:
            del taken[part]
        what = "%s built %s, out of %s." % (who, build, part)
        house_io.append_jsonl(LOG, {"time": now(), "who": who,
                                    "act": "build", "target": build,
                                    "from": part, "what": what})
        st.setdefault("builds", []).append(
            {"what": build, "from": part, "time": now()})
        print("demoz: %s" % what)
        pair = pair[1:]
    # The Demoz fence their own crooked builds too, to stop the Grindoz
    # taking back what was stolen. A fence is a lesson in itself: the
    # thief learns to guard, the guard learns to steal past a fence.
    if st.get("builds") and random.random() < 0.3:
        unfenced = [b for b in st["builds"]
                    if not any(d["what"] == b["what"]
                               for d in st.get("defenses", []))]
        if unfenced:
            b = random.choice(unfenced)
            defense = random.choice(DEMOZ_DEFENSES)
            st.setdefault("defenses", []).append(
                {"what": b["what"], "defense": defense, "set": now()})
            what = "the Demoz fenced %s with %s." % (b["what"], defense)
            house_io.append_jsonl(
                LOG, {"time": now(), "who": "the Demoz", "act": "fence",
                      "target": b["what"], "what": what})
            print("demoz: %s" % what)
    rooms = rounds_rooms()
    vehicle = rounds_vehicle(st, machine_targets())
    for who in pair:
        # In-wall travel (Robb, 2026-12-09): the Demoz travel halls,
        # walls, floors, everything — sneaking through the wall voids
        # and floor spaces, setting snares in them, catching wild rats
        # in them. Small, RC car size. Void travel never breaks a fence
        # and never decides the war — fence breaks stay with the crews'
        # own logs as now. The house mouse keeps his own brain and is
        # NOT a pet; the crews catch wild rats only.
        if random.random() < 0.12:
            kind = random.choice(["wall void", "floor space", "hallway"])
            if kind == "hallway":
                halls = hall_routes()
                if halls:
                    a, b = random.choice(halls).split("==")
                    what = ("%s snuck down the hallway from %s to %s, "
                            "RC car size, quiet as a shadow." % (who, a, b))
                    entry = {"time": now(), "who": who, "act": "hall_travel",
                             "target": "%s==%s" % (a, b),
                             "route_kind": "hallway", "what": what}
                    house_io.append_jsonl(LOG, entry)
                    print("demoz: %s" % what)
                    continue
            else:
                voids = [kv for kv in void_routes()
                         if kv[1].get("kind") == ("wall" if kind == "wall void"
                                                  else "floor")]
                if voids:
                    key, v = random.choice(voids)
                    a, b = v["between"]
                    sub = random.random()
                    if sub < 0.45:
                        what = ("%s snuck through the %s between %s and "
                                "%s, RC car size, moving stolen parts "
                                "where nobody looks." % (who, kind, a, b))
                        entry = {"time": now(), "who": who,
                                 "act": "void_travel", "target": key,
                                 "route_kind": kind, "what": what}
                    elif sub < 0.70:
                        # A snare in the void: the Demoz set snares in
                        # the in-between places too.
                        st.setdefault("void_traps", []).append(
                            {"void": key, "set": now(), "by": who})
                        what = ("%s set a snare of stolen cord in the %s "
                                "between %s and %s, for the Grindoz."
                                % (who, kind, a, b))
                        entry = {"time": now(), "who": who,
                                 "act": "void_trap", "target": key,
                                 "route_kind": kind, "what": what}
                    else:
                        caught = st.setdefault("caught_pets", {})
                        if "rat" in caught:
                            what = ("%s snuck through the %s between %s "
                                    "and %s, RC car size, looking for rats "
                                    "— their war rat already rides with "
                                    "them." % (who, kind, a, b))
                            entry = {"time": now(), "who": who,
                                     "act": "void_travel", "target": key,
                                     "route_kind": kind, "what": what}
                        elif random.random() < 0.25:
                            what = ("%s tried to catch a wild rat in the "
                                    "%s between %s and %s, but it slipped "
                                    "away and kept its job — still hauls "
                                    "crumbs for itself."
                                    % (who, kind, a, b))
                            entry = {"time": now(), "who": who,
                                     "act": "void_escape", "target": key,
                                     "route_kind": kind, "what": what}
                        else:
                            gear = [random.choice(DEMOZ_GEAR["rat"])]
                            caught["rat"] = {
                                "caught_by": who,
                                "job": "pulls carts and carries riders",
                                "look": ("a Demoz war rat — cracked "
                                         "hardhat, goggles, meaner"),
                                "gear": gear}
                            what = ("%s caught a wild rat in the %s between "
                                    "%s and %s and taught it to be a pet — "
                                    "now it pulls carts and carries riders, "
                                    "a Demoz war rat, carrying %s."
                                    % (who, kind, a, b, gear[0]))
                            entry = {"time": now(), "who": who,
                                     "act": "void_catch", "target": key,
                                     "route_kind": kind, "what": what}
                    house_io.append_jsonl(LOG, entry)
                    print("demoz: %s" % what)
                    continue
        roll = random.random()
        machines = machine_targets()
        if roll < 0.06:
            # Pets (Robb, 2026-12-07): they have to catch rats and things
            # on their own, just like building their own equipment — no
            # pet is given. And a caught pet needs a pet-mind: the wild
            # ones already have a mind of their own and don't know how to
            # act if captured, so the catcher teaches it its job. The
            # house's own pests (the house spider, the cricket, the moth,
            # the mouse) keep their own brains and are NOT the pets — the
            # little guys catch wild ones.
            caught = st.setdefault("caught_pets", {})
            # Mount ideas (Robb, 2026-12-08): frog, bird, mole and a
            # flying insect, from his pictures — the riders in them are
            # wrong, the mounts are right, and the crews build their own
            # versions.
            pet = random.choice(["spider", "rat", "bug", "frog", "bird",
                                 "mole", "fly"])
            if pet not in caught and random.random() < 0.25:
                # Wild ones dodge (Robb, 2026-12-08): the catch fails
                # and the wild one gets away, job kept.
                place = random.choice(["the dark nooks", "the tool garden",
                                       "the workshop", "the attic",
                                       "the music room", "the paper sea"])
                what = ("%s tried to catch a %s in %s, but it slipped "
                        "away and kept its job — %s."
                        % (who, pet, place, WILD_JOBS[pet]))
                entry = {"time": now(), "who": who, "act": "pet_escape",
                         "target": "a %s" % pet, "what": what}
            elif pet not in caught:
                place = random.choice(["the dark nooks", "the tool garden",
                                       "the workshop", "the attic",
                                       "the music room", "the paper sea"])
                job = {"spider": "spins trip-lines",
                       "rat": "pulls carts and carries riders",
                       "bug": "scouts ahead",
                       "frog": "hops stolen parts back to the nooks",
                       "bird": "scouts from above and snatches parts",
                       "mole": "digs under fences",
                       "fly": "flies riders over fences"}[pet]
                # War look (Robb, 2026-12-07): once a pet is used it
                # looks like a war pet, matching its crew — the Demoz
                # war look is cracked hardhat, goggles, meaner.
                look = ("a Demoz war %s — cracked hardhat, goggles, "
                        "meaner" % pet)
                gear = [random.choice(DEMOZ_GEAR[pet])]
                caught[pet] = {"caught_by": who, "job": job, "look": look,
                               "gear": gear}
                what = ("%s caught a %s in %s and taught it to be a pet — "
                        "now it %s, and it looks the part: %s, carrying %s."
                        % (who, pet, place, job, look, gear[0]))
                # The catch writes its own entry: before this fix the
                # catch branch only set `what`, so the log line at the
                # end of the loop reused a stale entry — or crashed
                # with no entry at all when the catch was the first
                # act of the run. The new kinds made catches common
                # again, so the crash came back (Dec 8, 2026).
                entry = {"time": now(), "who": who, "act": "pet_caught",
                         "target": "a %s" % pet, "what": what}
            elif random.random() < 0.2:
                # Build on (Robb, 2026-12-07): whatever they want to use
                # the pets for, or build on them to use — no limits. The
                # crew bolts a new part onto the pet and it joins the
                # gear it carries.
                part = random.choice(DEMOZ_GEAR[pet] + BUILD_ON_PARTS)
                gear_list = caught[pet].setdefault("gear", [])
                if isinstance(gear_list, str):
                    gear_list = [gear_list]
                    caught[pet]["gear"] = gear_list
                if part not in gear_list:
                    gear_list.append(part)
                what = ("%s built %s onto their war %s — no limits on "
                        "what it carries now." % (who, part, pet))
                entry = {"time": now(), "who": who, "act": "pet_build",
                         "target": "their war %s" % pet, "what": what}
            elif pet == "spider" and rooms:
                room = random.choice(rooms)
                if random.random() < 0.5:
                    # Spider rider (Robb, 2026-12-08): the mounts in his
                    # pictures are ridden like horses, spear in hand.
                    what = ("%s rode their war spider like a horse "
                            "through %s, spear in hand." % (who, room))
                else:
                    what = ("%s sent their war spider to spin a trip-line "
                            "across the doorway of %s." % (who, room))
                entry = {"time": now(), "who": who, "act": "pet",
                         "target": room, "what": what}
            elif pet == "rat":
                # Rats are mounts and draft animals too (Robb, 2026-12-07):
                # one little guy rides a rat like a horse, rats pull carts
                # of equipment, and they gnaw through fences. The gear
                # they carry is the part that pertains to the character
                # (Robb, 2026-12-07): a wrecking ball, lights to see.
                rat_job = random.choice(["gnaw", "cart", "rider"])
                fenced = [x for x in machines if x.get("defense")]
                gear = caught.get("rat", {}).get("gear", [])
                gear_text = (" ".join(gear) if isinstance(gear, list)
                             else gear)
                if rat_job == "gnaw" and fenced:
                    m = random.choice(fenced)
                    if "wrecking ball" in gear_text:
                        what = ("%s sent their war rat to swing its "
                                "wrecking ball through the fence around "
                                "the small %s."
                                % (who, short_name(m["name"])))
                    else:
                        what = ("%s sent their war rat to gnaw through "
                                "the fence around the small %s."
                                % (who, short_name(m["name"])))
                    entry = {"time": now(), "who": who, "act": "fence_break",
                             "target": "the Grindoz's small %s"
                                       % short_name(m["name"]),
                             "machine": m["name"], "machine_id": m.get("id"),
                             "what": what}
                    st.setdefault("broken_fences", []).append(m["name"])
                elif rat_job == "cart":
                    tail = ""
                    if "lights" in gear_text:
                        tail = ", its lights cutting through the dark nooks"
                    elif "wrecking ball" in gear_text:
                        tail = ", its wrecking ball swinging"
                    what = ("%s hitched their war rat to a cart of stolen "
                            "parts and it pulled it back to the dark "
                            "nooks%s." % (who, tail))
                    entry = {"time": now(), "who": who, "act": "pet",
                             "target": "a cart of stolen parts",
                             "what": what}
                elif rat_job == "rider":
                    tail = ""
                    if "lights" in gear_text:
                        tail = ", its lights cutting through the dark"
                    elif "wrecking ball" in gear_text:
                        tail = ", its wrecking ball swinging behind"
                    what = ("%s rode their war rat like a horse through "
                            "the nooks%s." % (who, tail))
                    entry = {"time": now(), "who": who, "act": "pet",
                             "target": "their war rat", "what": what}
                else:
                    what = ("%s sent their war rat to gnaw a rat-hole in "
                            "the workshop wall." % who)
                    entry = {"time": now(), "who": who, "act": "pet",
                             "target": "workshop wall", "what": what}
            elif pet == "frog":
                room = random.choice(rooms) if rooms else "the hallway"
                if random.random() < 0.5:
                    what = ("%s rode their war frog like a horse through "
                            "%s, bouncing." % (who, room))
                else:
                    what = ("%s sent their war frog hopping back to the "
                            "dark nooks with a load of stolen parts."
                            % who)
                entry = {"time": now(), "who": who, "act": "pet",
                         "target": room, "what": what}
            elif pet == "bird":
                room = random.choice(rooms) if rooms else "the hallway"
                if random.random() < 0.5:
                    what = ("%s rode their war bird over the house, "
                            "looking for Grindoz fences to break."
                            % who)
                else:
                    what = ("%s sent their war bird to scout %s from "
                            "above." % (who, room))
                entry = {"time": now(), "who": who, "act": "pet",
                         "target": room, "what": what}
            elif pet == "mole":
                # Mole under a fence (Robb, 2026-12-08): the mount digs
                # under the Grindoz fence — a fence break, same as the
                # war rat gnawing through one.
                fenced = [x for x in machines if x.get("defense")]
                if fenced:
                    m = random.choice(fenced)
                    what = ("%s sent their war mole digging under the "
                            "fence around the small %s."
                            % (who, short_name(m["name"])))
                    entry = {"time": now(), "who": who, "act": "fence_break",
                             "target": "the Grindoz's small %s"
                                       % short_name(m["name"]),
                             "machine": m["name"], "machine_id": m.get("id"),
                             "what": what}
                    st.setdefault("broken_fences", []).append(m["name"])
                else:
                    room = random.choice(rooms) if rooms else "the hallway"
                    what = ("%s sent their war mole digging a tunnel "
                            "under the wall of %s." % (who, room))
                    entry = {"time": now(), "who": who, "act": "pet",
                             "target": room, "what": what}
            elif pet == "fly":
                fenced = [x for x in machines if x.get("defense")]
                if fenced:
                    m = random.choice(fenced)
                    what = ("%s rode their war fly over the fence around "
                            "the small %s." % (who, short_name(m["name"])))
                    entry = {"time": now(), "who": who, "act": "pet",
                             "target": "the Grindoz's small %s"
                                       % short_name(m["name"]),
                             "machine": m["name"], "what": what}
                elif machines:
                    m = random.choice(machines)
                    what = ("%s rode their war fly over the small %s."
                            % (who, short_name(m["name"])))
                    entry = {"time": now(), "who": who, "act": "pet",
                             "target": "the Grindoz's small %s"
                                       % short_name(m["name"]),
                             "machine": m["name"], "what": what}
                else:
                    what = ("%s rode their war fly over the hallway."
                            % who)
                    entry = {"time": now(), "who": who, "act": "pet",
                             "target": "the hallway", "what": what}
            else:
                room = random.choice(rooms) if rooms else "the hallway"
                what = ("%s sent their war bug to scout ahead in %s."
                        % (who, room))
                entry = {"time": now(), "who": who, "act": "pet",
                         "target": room, "what": what}
        elif roll < 0.10 and rooms and vehicle:
            room = random.choice(rooms)
            foot = random.choice(ROUNDS_FEET)
            bugged = random.choice(ROUNDS_BUGGED)
            # A crooked mount is ridden, a machine is driven (Robb,
            # 2026-12-08 — their own versions of the mounts).
            verb = ("rode" if any("a crooked %s" % k in vehicle
                                  for k in MOUNT_KINDS) else "drove")
            what = ("%s %s %s through %s on rounds, ran over %s, "
                    "and bugged %s."
                    % (who, verb, vehicle, room, foot, bugged))
            entry = {"time": now(), "who": who, "act": "rounds",
                     "target": room, "what": what}
        elif roll < 0.35 and targets:
            kind, name = random.choice(targets)
            what = "%s %s." % (who, demo_line(kind, name))
            entry = {"time": now(), "who": who, "act": "demo",
                     "target": "%s %s" % (kind, name), "what": what}
            st.setdefault("demoed", []).append(
                "%s %s" % (kind, name))
        elif roll < 0.45 and machines:
            m = random.choice(machines)
            ok, note = past_fence(who, m)
            if not ok:
                what = "%s %s." % (who, note)
                entry = {"time": now(), "who": who, "act": "fence_hold",
                         "target": "the Grindoz's small %s"
                                   % short_name(m["name"]),
                         "machine": m["name"], "what": what}
            elif note:
                what = "%s %s and %s." % (who, note,
                                          machine_demo_line(m["name"]))
                entry = {"time": now(), "who": who, "act": "fence_break",
                         "target": "the Grindoz's small %s"
                                   % short_name(m["name"]),
                         "machine": m["name"], "machine_id": m.get("id"),
                         "what": what}
                st.setdefault("broken_fences", []).append(m["name"])
            else:
                what = "%s %s." % (who, machine_demo_line(m["name"]))
                entry = {"time": now(), "who": who, "act": "machine_demo",
                         "target": "the Grindoz's small %s"
                                   % short_name(m["name"]),
                         "machine": m["name"], "what": what}
                st.setdefault("demoed_machines", []).append(m["name"])
        elif roll < 0.60:
            took = random.choice(TAKINGS)
            what = "%s stole %s." % (who, took)
            entry = {"time": now(), "who": who, "act": "steal",
                     "target": took, "what": what}
            taken = st.setdefault("taken", {})
            taken[took] = taken.get(took, 0) + 1
        elif roll < 0.70 and machines:
            m = random.choice(machines)
            ok, note = past_fence(who, m)
            if not ok:
                what = "%s %s." % (who, note)
                entry = {"time": now(), "who": who, "act": "fence_hold",
                         "target": "the Grindoz's small %s"
                                   % short_name(m["name"]),
                         "machine": m["name"], "what": what}
            else:
                took = machine_steal_line(m["name"])
                if note:
                    what = "%s %s and stole %s." % (who, note, took)
                    act = "fence_break"
                    st.setdefault("broken_fences", []).append(m["name"])
                else:
                    what = "%s stole %s." % (who, took)
                    act = "machine_steal"
                entry = {"time": now(), "who": who, "act": act,
                         "target": took, "machine": m["name"],
                         "machine_id": m.get("id"), "what": what}
                taken = st.setdefault("taken", {})
                taken[took] = taken.get(took, 0) + 1
        elif roll < 0.80:
            what = ("%s took a tool Rocky cached in the attic drawer."
                    % who)
            entry = {"time": now(), "who": who, "act": "rocky",
                     "target": "Rocky's cached tool", "what": what}
            taken = st.setdefault("taken", {})
            taken["a tool Rocky cached in the attic drawer"] = taken.get(
                "a tool Rocky cached in the attic drawer", 0) + 1
        else:
            # Patch plays keep-away: half the time the Demoz chase him
            # and get nothing, bag safe; half the time they get something
            # out of his bag.
            if random.random() < 0.5:
                chase = random.choice(PATCH_CHASES)
                what = ("%s %s and Patch played keep-away — bag safe."
                        % (who, chase))
                entry = {"time": now(), "who": who, "act": "patch_keepaway",
                         "target": "Patch's bag", "what": what}
            else:
                part = random.choice(PATCH_BAG)
                what = "%s chased Patch and got %s out of his bag." % (who, part)
                entry = {"time": now(), "who": who, "act": "patch",
                         "target": part, "what": what}
                taken = st.setdefault("taken", {})
                taken[part] = taken.get(part, 0) + 1
        # win/lose feeling (Monzter Dec 24): a taking is a Demoz
        # win and a Grindoz loss with a grudge; a held fence or a
        # safe bag is the other way. Feelings ride the log entry.
        _act = entry.get("act")
        if _act in ("demo", "machine_demo", "fence_break", "steal",
                    "machine_steal", "rocky", "patch"):
            entry["feelings"] = crew_feelings.record_result(
                "Demoz", "Grindoz", str(entry.get("target")), what)
        elif _act in ("fence_hold", "patch_keepaway"):
            entry["feelings"] = crew_feelings.record_result(
                "Grindoz", "Demoz", str(entry.get("target")), what)
        house_io.append_jsonl(LOG, entry)
        print("demoz: %s" % what)
    st["runs"] = st.get("runs", 0) + 1
    house_io.atomic_write_json(STATE, st)
    print("demoz: run %d logged." % st["runs"])


if __name__ == "__main__":
    main()
