#!/usr/bin/env python3
"""Pest brains — each pest has its own little brain and actions,
coded like Patch's brain in brain_house.py (PATCH_BRAIN).

Researched 2026-11-06, real habits only, sources in the research notes.
Patch brain is the model: senses in order, rooms, habits, memory, scout.
Each pest below gets the same shape: senses first, then habit, memory, action.

Corrections from the research (honest, not the first guess):
- Moth: clothes moths AVOID light and prefer dark. Adults do not feed at all;
  only the larvae eat, wool/silk/keratin. The flutter-at-a-lamp moth is an
  outdoor moth that flew in. So the house moth hides in the dark and its
  larvae eat edges, it does not circle lights.
- Mouse: poor vision, keen smell/hearing, whiskers. Thigmotaxis = wall-hugging.
"""
import json, os, random, sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state", "state.json")
LOG = os.path.join(HERE, "state", "pest-log.jsonl")
DEMOZ_STATE = os.path.join(HERE, "state", "demoz-state.json")
sys.path.insert(0, HERE)
import brain_house as bh

def now():
    return datetime.now(timezone.utc).isoformat()

# --- Little brains, Patch-shaped ---
PEST_BRAINS = {
    "mouse": {
        "species": "house mouse, Mus musculus",
        "senses": {"smell": 1.0, "hearing": 0.9, "touch_whiskers": 0.9, "sight": 0.3},
        "habit": ["nocturnal, peak 1-2 hours after dark", "thigmotaxis: travel along walls, whiskers on the wall, never cross open space",
                  "gnawing: teeth grow ~15 cm/year, must gnaw wood/wire to wear them down",
                  "nest: shredded paper, fabric, insulation, in a wall void close to food",
                  "squeeze through a 1/4 inch gap", "eat 15-20 times a day, nibble more than it eats",
                  "sleep ~12.5 hours a day, in the nest", "territorial, one dominant male"],
        "memory": ["where the wall runs are", "what it gnawed", "where the nest is"],
        "scout": ["new wall runs", "new gaps to squeeze through"],
        "action": "gnaw_wall",
    },
    "moth": {
        "species": "webbing clothes moth, Tineola bisselliella",
        "senses": {"smell_keratin": 1.0, "dark": 0.9, "sight": 0.3},
        "habit": ["AVOIDS light, prefers dim/dark — clothes moths do not circle lamps",
                  "adult does not feed at all; only goal is reproduce",
                  "larvae eat wool, silk, fur, keratin; spin silk mats to feed under",
                  "female lays 30-200 eggs in a cluster, glued to fabric",
                  "larvae hide under carpet edges, furniture, folds of cloth",
                  "weak flier, flutters rather than flies"],
        "memory": ["which wool edge it ate", "where the dark fold is"],
        "scout": ["new wool, silk, fur to lay eggs on"],
        "action": "eat_edge",
    },
    "spider": {
        "species": "common house spider, Parasteatoda tepidariorum",
        "senses": {"vibration": 1.0, "smell": 0.5, "sight": 0.3},
        "habit": ["sit-and-wait in a cobweb in a corner, ceiling-wall junction",
                  "feels prey by vibration through silk, via leg receptors; poor vision",
                  "stays in one web days to weeks; moves only when prey drops or web is damaged",
                  "female is a homebody, same web for months; male wanders at night looking for females",
                  "eats flies, moths, beetles, crickets that blunder in",
                  "wraps prey in silk from a distance, then drags it back"],
        "memory": ["which corner the web is in", "what vibrated last"],
        "scout": ["a new corner, when the old web goes quiet"],
        "action": "wait_and_wrap",
    },
    "cricket": {
        "species": "field cricket, Gryllus spp.",
        "senses": {"hearing": 1.0, "touch_antennae": 0.9, "sight_night": 0.7},
        "habit": ["nocturnal, hides by day under things, active at dusk",
                  "ONLY males chirp, by stridulation: rubbing forewings together",
                  "chirp to attract females and defend territory; chirp rate rises with temperature",
                  "long antennae to feel in the dark", "jumps to escape danger",
                  "solitary, eats decaying matter, fabric, paper, dead insects"],
        "memory": ["where the dark hiding spot is", "what temperature the chirp was"],
        "scout": ["a new dark corner to hide in"],
        "action": "chirp_and_jump",
    },
    "raccoon": {
        "species": "raccoon, Procyon lotor",
        "senses": {"touch_hands": 1.0, "smell": 0.9, "sight_night": 0.8},
        "habit": ["nocturnal, most active dusk to dawn", "dexterous hands: five long fingers, thousands of nerve endings",
                  "opens latches, jars, doors, lids; remembers how months later",
                  "learns by mimicking other raccoons", "caches food: stashes extra to eat later",
                  "runs fixed night routes, remembers trash schedules",
                  "omnivore: fruit, nuts, insects, mice, garbage, whatever is accessible",
                  "den in attics, raids in teams: one tugs, one wedges a paw in"],
        "memory": ["which latch it opened", "where the stash is", "what route worked"],
        "scout": ["a new drawer, latch, or stash spot"],
        "action": "open_and_cache",
        # Purpose — Robb's call, 2026-11-23 ("All of the above"): the caching
        # finally has a why. All three stand together.
        # Gear — Robb's call, 2026-11-23: lock picking tools and a jeweler's
        # magnifier headset, for the latch-tester and drawer-rememberer work.
        "gear": ["lock picking tools", "jeweler's magnifier headset"],
        "purpose": ["tool-lender: the attic stash is the house's tool library — GreY or the Grindoz need a tool, Rocky has one cached; he lends, never gives — raccoons trade",
                    "latch-tester: every new latch or lock the house builds, Rocky tests it — if he beats it, it wasn't good enough; he beat a two-motion latch on try 2 by watching GreY",
                    "drawer-rememberer: he remembers every drawer he opened — the one who knows where things are hidden; something's lost, ask Rocky"],
    },
}

def log_action(pest, action, detail, extra=None):
    entry = {"time": now(), "pest": pest, "action": action, "detail": detail}
    if extra:
        entry.update(extra)
    with open(LOG, "a") as f:
        f.write(json.dumps(entry) + "\n")
    print(json.dumps(entry))
    return entry

def _gnaw_targets(s):
    """Wall voids the mouse may gnaw, in a fixed order — the rotation.
    The library<->keeping-room void is NEVER a target: GreY's pine post
    stands there already, and the mouse's hole in that wall void is his
    (P150, Robb's call) — never gnawed, never sealed, never a target."""
    voids = s.get("wall_voids", {})
    return [k for k in voids if k != "library==the keeping room"]

def act_mouse(s):
    # Rotation (Robb, 2026-12-09): the mouse finds new spots and walls
    # in between everything — he travels the wall voids and floor spaces
    # between rooms and gnaws a different one each run, not the same
    # door every time. Every fourth run he goes back to GreY's pine post
    # by the keeping-room door — the post is one of his spots, it still
    # wears, and GreY still sets a fresh one from wood stock when it is
    # chewed to the nub. His hole stays his (P150): the nest in the wall
    # void is untouched, and the library<->keeping-room void is never a
    # gnaw target. His teeth grow and MUST be worn down, so the gnawing
    # can't stop; it just needs new places to go.
    gnaw = s.setdefault("mouse_gnaw",
                        {"index": 0, "last_spot": None,
                         "room": "mouse nest in the wall"})
    post = s.get("gnaw_post")
    targets = _gnaw_targets(s)
    if post and post.get("wear", 0) > 0 and (gnaw["index"] % 4 == 3):
        gnaw["index"] += 1
        before = post["wear"]
        post["wear"] = round(max(0.0, before - 0.05), 3)
        if post["wear"] <= 0.2:
            stock = s.get("materials_stock", {})
            wood = stock.get("wood", 0) if isinstance(stock, dict) else 0
            if wood >= 1:
                stock["wood"] = wood - 1
                post["wear"] = 1.0
                post["replaced"] = post.get("replaced", 0) + 1
                log_action("mouse", "gnaw_wall",
                           "ran along the wall (thigmotaxis, whiskers on it), chewed the pine post by the keeping-room door to the nub (was %.3f) — GreY set a fresh post from the materials room (wood stock now %d), the keeping-room door untouched at its weight, nested shredded paper in the wall void, nocturnal"
                           % (before, stock["wood"]))
                return "gnawed the post to the nub, fresh post set"
            log_action("mouse", "gnaw_wall",
                       "ran along the wall (thigmotaxis, whiskers on it), chewed the pine post by the keeping-room door to the nub — no wood left in the materials room for a fresh one, so the teeth went back to the door")
            # fall through to the door gnaw below
        else:
            log_action("mouse", "gnaw_wall",
                       "ran along the wall (thigmotaxis, whiskers on it), gnawed the pine post by the keeping-room door from %.3f to %.3f, teeth worn down, the keeping-room door untouched, nested shredded paper in the wall void, nocturnal"
                       % (before, post["wear"]))
            return "gnawed the post"
    elif targets:
        gnaw["index"] += 1
        key = targets[(gnaw["index"] - 1) % len(targets)]
        void = s["wall_voids"][key]
        a, b = void["between"]
        before = void.get("gnawed", 0.0)
        void["gnawed"] = round(min(1.0, before + 0.05), 3)
        void["runs"] = void.get("runs", 0) + 1
        gnaw["last_spot"] = key
        gnaw["room"] = b
        log_action("mouse", "gnaw_wall",
                   "ran along the wall (thigmotaxis, whiskers on it), slipped through the %s void between %s and %s, gnawed the wood in between from %.3f to %.3f, teeth worn down, nested shredded paper in the wall void, nocturnal — a new spot, not the same door every run"
                   % (void.get("kind", "wall"), a, b, before, void["gnawed"]))
        return "gnawed the %s void between %s and %s" % (void.get("kind", "wall"), a, b)
    # Eyes (Robb, 2026-11-22): report the door's real weight before and
    # after the gnaw, from state — not the same line every run. The door
    # is a house rule now — the mouse can propose changing it.
    door_name = s.get("house_rules", {}).get("mouse_gnaw_door", "feeling->memory")
    d = s["doors"].get(door_name)
    if not d:
        log_action("mouse", "gnaw_wall",
                   "ran along the wall (thigmotaxis, whiskers on it) — %s door is missing from state, nothing to gnaw, nested shredded paper in the wall void anyway" % door_name)
        return "door missing, nothing gnawed"
    before = d["weight"]
    d["weight"] = round(max(0.2, d["weight"] - 0.05), 3)
    log_action("mouse", "gnaw_wall",
               "ran along the wall (thigmotaxis, whiskers on it), gnawed %s from %.3f to %.3f, "
               "nested shredded paper in the wall void, nocturnal" % (door_name, before, d["weight"]))
    # Propose a rule change — only from what the mouse's own whiskers see.
    # The pattern: this door is at the floor and the gnaw changes nothing.
    # A door that cannot be worn down is not a door to gnaw.
    if before == d["weight"] and before <= 0.2:
        try:
            import proposals
            doors = s.get("doors", {})
            heaviest = max(doors.items(),
                           key=lambda kv: kv[1].get("weight", 0) if isinstance(kv[1], dict) else 0)
            if heaviest[0] != door_name:
                proposals.propose(
                    "the mouse", "mouse_gnaw_door", {"mouse_gnaw_door": heaviest[0]},
                    "%s is at %.3f, the floor — the gnaw changed nothing. %s is heaviest at %.3f, teeth need wood that gives"
                    % (door_name, before, heaviest[0], heaviest[1].get("weight", 0)),
                    "%s gnawed from %.3f to %.3f, no change; heaviest door in the house is %s at %.3f"
                    % (door_name, before, d["weight"], heaviest[0], heaviest[1].get("weight", 0)))
        except Exception as exc:
            print("proposal check failed: %s" % exc)
    return "gnawed %s" % door_name

def act_moth(s):
    # Eyes: the music room has to really be there to eat its wool edge.
    # Room keys are sentences ("moth in the music room"), so match the
    # name anywhere in the key, not just at the start.
    room = None
    for key, val in s.get("small_rooms", {}).items():
        if "music room" in key.lower():
            room = val
            break
    if room is None:
        detail = "hid in the dark (avoids light) — music room is missing from state, no wool edge to eat"
    else:
        detail = ("hid in the dark (avoids light), larvae ate the edge of a wool like in the music room "
                  "(%s), spun a silk mat to feed under, adult did not feed" % (room.get("filled_with") or "no description")[:80])
    log_action("moth", "eat_edge", detail)
    return "ate a wool edge in the dark"

def act_spider(s):
    # Eyes: check the pest log for real — has the moth been active (prey
    # nearby), or is the web quiet? Report what is actually true.
    moth_last = None
    try:
        with open(LOG) as f:
            for line in f:
                if not line.strip():
                    continue
                try:
                    e = json.loads(line)
                except ValueError:
                    continue
                if e.get("pest") == "moth":
                    moth_last = e.get("time")
    except OSError:
        moth_last = None
    if moth_last:
        detail = ("sat in the corner cobweb, felt a vibration through silk, wrapped the prey and dragged it back, "
                  "stayed in the same web — moth was last active %s, prey nearby" % str(moth_last)[:19])
    else:
        detail = ("sat in the corner cobweb, felt nothing through the silk — no moth in the log, web quiet, "
                  "stayed in the same web")
    log_action("spider", "wait_and_wrap", detail)
    # Seconding: the spider reads the pest log too — if the mouse's last
    # gnaw changed nothing, it backs the mouse's proposal to move doors.
    try:
        import proposals
        mouse_last = None
        with open(LOG) as f:
            for line in f:
                if not line.strip():
                    continue
                try:
                    e = json.loads(line)
                except ValueError:
                    continue
                if e.get("pest") == "mouse":
                    mouse_last = e.get("detail", "")
        if mouse_last and "from 0.200 to 0.200" in mouse_last:
            for prop in proposals.open_proposals():
                if prop["rule"] == "mouse_gnaw_door":
                    proposals.second("the spider", prop["id"])
    except OSError:
        pass
    except Exception as exc:
        print("second check failed: %s" % exc)
    return "waited, felt vibration, wrapped prey"

def act_cricket(s):
    # Eyes: the low light room has to really be there to hide in by day.
    # Room keys are sentences ("cricket in the low light room"), so match
    # the name anywhere in the key, not just at the start.
    room = None
    for key, val in s.get("small_rooms", {}).items():
        if "low light room" in key.lower():
            room = val
            break
    if room is None:
        detail = "male chirped at night by rubbing forewings (stridulation) — low light room is missing from state, hid by day wherever was dark, jumped away when Patch came close"
    else:
        detail = ("male chirped at night by rubbing forewings (stridulation), hid by day in the low light room "
                  "(%s), jumped away when Patch came close" % (room.get("filled_with") or "no description")[:80])
    log_action("cricket", "chirp_and_jump", detail)
    return "chirped at night, jumped away"

def act_raccoon(s):
    # Getting his tools back (Robb, 2026-12-07): the Demoz steal tools
    # Rocky cached, so Rocky figures out a way to get them back — he
    # trades, he sneaks, he leaves a decoy. Raccoons trade, never give.
    # The Demoz drop the part from their tally when they read this log.
    if os.path.exists(DEMOZ_STATE) and random.random() < 0.5:
        with open(DEMOZ_STATE) as f:
            taken = json.load(f).get("taken", {})
        rocky_tools = [k for k in taken if "Rocky" in k]
        if rocky_tools:
            part = random.choice(rocky_tools)
            way = random.choice([
                "left a shiny bottle cap in the dark nooks and took %s back while they fought over it" % part,
                "snuck into the dark nooks at night and took %s back while they slept" % part,
                "left a decoy wrench in the nooks and took %s back while they grabbed the fake" % part,
            ])
            log_action("raccoon", "get_tool_back",
                       "Rocky went to get his tool back from the Demoz — "
                       + way + ". Raccoons trade, never give.",
                       {"take_back": {"part": part, "time": now(),
                                      "who": "Rocky"}})
            return "got his tool back from the Demoz"
    # The bait test, Robb's idea 2026-11-22: GreY put a shiny brass wrench
    # in a latched drawer while Rocky watched. Rocky knows what's in there
    # now, so he has a reason to try the latch. The latch has two moves
    # (press-and-slide) and Rocky's fingers learn one move per try — that
    # is the house's own rule, from the OrE's manual margin.
    # Try one learns the press. Try two learns the slide and beats it.
    # No rigging: the outcome comes from his own attempts, logged each time.
    bait = s.get("rocky_bait")
    if bait and bait.get("status") == "waiting" and bait.get("seen_by_rocky"):
        bait["attempts"] = bait.get("attempts", 0) + 1
        moves = bait.get("moves_learned", 0) + 1
        bait["moves_learned"] = moves
        if moves >= 2:
            bait["status"] = "taken"
            log_action("raccoon", "beat_latch_and_cache",
                       "Rocky went back to the latched drawer GreY put the shiny brass wrench in while he watched — "
                       "try %d, he remembered the press from last time and worked the slide this time, "
                       "the two-motion latch opened, he took the brass wrench and cached it in his stash. "
                       "First latched drawer he ever beat." % bait["attempts"])
            return "beat the two-motion latch, cached the brass wrench"
        log_action("raccoon", "try_latch",
                   "Rocky went back to the latched drawer GreY put the shiny brass wrench in while he watched — "
                   "try %d, he got the press with his long fingers but could not find the slide, "
                   "the latch held, the wrench is still inside. He learned the press." % bait["attempts"])
        return "tried the latch, learned the press"
    # Eyes: he opens drawers that have NO latch yet — say so. The latched
    # ones are the bait test above, not this line.
    log_action("raccoon", "open_and_cache",
               "used long sensitive fingers to open an unlatched drawer in the attic, took a tool, "
               "cached it in a stash to eat/use later, remembered the drawer")
    return "opened an unlatched drawer, cached a tool"

ACTIONS = {"mouse": act_mouse, "moth": act_moth, "spider": act_spider,
           "cricket": act_cricket, "raccoon": act_raccoon}

def main():
    s = bh.load()
    for pest, fn in ACTIONS.items():
        fn(s)
        # each pest also leaves a Patch-heard trail entry, like Patch's own sniff log
        bh.patch_sniff(s, f"{pest} acted on its own brain: {PEST_BRAINS[pest]['action']}")
    bh.save(s)
    print(f"all five pest brains acted. rooms={len(s['small_rooms'])} trail={len(s['patch_trail'])}")

if __name__ == "__main__":
    main()
