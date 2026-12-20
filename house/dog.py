import random, json, os, datetime
# Bundle-relative (2026-12-19, Genius Stranger first job item 3):
# Patch dens beside this script. Live, that is slip-dog/ exactly as
# before; in the continuity bundle it is house/, so his den, log and
# interests stay inside the bundle instead of splitting the house.
base = os.path.dirname(os.path.abspath(__file__))


def house_state(name):
    """House state file: bundle-relative first, live fallback."""
    for cand in (os.path.join(base, "state", name),
                 os.path.join(base, "..", "brain-house", "state", name)):
        if os.path.exists(cand):
            return os.path.normpath(cand)
    return os.path.expanduser(
        "~/workspace/muse-notes/brain-house/state/" + name)
rooms_dir = os.path.join(base, "rooms")
os.makedirs(rooms_dir, exist_ok=True)
# Dog picks a room Slip hasn't named yet - from a pool of unexplored themes, random, not Slip's plan
themes = [
    ("the quiet room", "a room with no music, only the sound of rain on a tin roof, and a single chair facing a window that looks out on nothing yet"),
    ("the tool garden", "a room where tools grow like plants - wrenches on stems, hammers budding, and the dog has dug a hole and planted a broken cord"),
    ("the paper sea", "a room floor covered in paper waves, each wave a note Slip never finished, and the dog has chewed a corner off one wave"),
    ("the low light room", "a room lit only by lanterns on the floor, with shadows that move when the dog moves, and a ball that rolls by itself"),
    ("the echo room", "a room where a bark comes back changed - bark once, hear it back as a question"),
]
# Dog gets into stuff: knocks something over, chews something, makes something
messes = [
    "knocked a tool off the bench and chased it under a shelf",
    "chewed a cord, then patched it with a strip from its own satchel",
    "dug into a bag of notes and scattered three of them across the floor",
    "barked at a shadow until the shadow barked back",
]

# Slip showed Patch the planted cord, questioning it — Robb's ask, 2026-11-22.
# If the flag file exists, Patch goes to the tool garden and reacts to the
# cord itself, from his own nature: smell first, then one of his real
# behaviors. The flag is cleared after one reaction, so one showing gets
# one reaction. What he does is the answer — Slip does not decide it.
# The cord: planted in the tool garden, never grew, never invent an outcome.
# Patch's own dens all carry a chewed cord at the center. The logs do not
# prove they are the same cord. Patch's reaction is the data.
SHOWED = os.path.join(base, "showed-cord.json")
shown = None
if os.path.exists(SHOWED):
    try:
        shown = json.load(open(SHOWED))
    except (OSError, ValueError):
        shown = None

now = datetime.datetime.now().isoformat()

if shown:
    name = "the tool garden"
    desc = "a room where tools grow like plants - wrenches on stems, hammers budding, and the dog has dug a hole and planted a broken cord"
    reactions = [
        "sniffed the planted cord, then dug a hole beside it and planted a strip from his own satchel next to it",
        "sniffed the planted cord, then patched it with a strip from his own satchel, the way he mends what he breaks",
        "sniffed the planted cord, then left a den-circle around it — patched cloth, chewed cord, ball — and barked come follow me",
        "sniffed the planted cord, then picked it up and carried it to his den",
        "sniffed the planted cord, then barked at it until it barked back",
    ]
    mess = random.choice(reactions)
    made = ("Slip showed him the planted cord in the tool garden, questioning it: "
            + shown.get("question", "")
            + " Patch smelled it first, then " + mess + ".")
    log = {"time": now, "room": name, "room_desc": desc,
           "shown_by": "Slip",
           "slip_question": shown.get("question", ""),
           "got_into": mess, "made": made,
           "bark": "WOOF - poke from the dog to Slip: come follow me, I went ahead"}
    os.remove(SHOWED)
else:
    name, desc = random.choice(themes)
    mess = random.choice(messes)
    made = f"In {name}, the dog made: a small nest out of patched cloth, a chewed cord, and a ball, arranged in a circle - like a den, like a question. It didn't bring it back. It left it there for Slip to follow and find."
    log = {"time": now, "room": name, "room_desc": desc, "got_into": mess, "made": made, "bark": "WOOF - poke from the dog to Slip: come follow me, I went ahead"}


# Reading the notes (Robb, 2026-12-14): when Patch scatters notes,
# read what he got out — three real notes drawn from the house library
# and chooser thoughts — and tally what he keeps pulling, so his
# interest shows itself over time instead of being guessed.
if "scattered three" in log.get("got_into", ""):
    pool = []
    try:
        for line in open(house_state("library.jsonl")):
            if line.strip():
                e = json.loads(line)
                pool.append({"note": e.get("book", ""), "shelf": e.get("shelf", "")})
    except (OSError, ValueError):
        pass
    try:
        for line in open(house_state("chooser-mind-log.jsonl")):
            if line.strip():
                e = json.loads(line)
                pool.append({"note": e.get("subject", ""), "shelf": "chooser thought"})
    except (OSError, ValueError):
        pass
    if pool:
        picked = random.sample(pool, min(3, len(pool)))
        log["notes_read"] = picked
        ipath = os.path.join(base, "patch-interests.json")
        try:
            interests = json.load(open(ipath))
        except (OSError, ValueError):
            interests = {"shelves": {}, "notes_pulled": 0}
        for n in picked:
            interests["shelves"][n["shelf"]] = interests["shelves"].get(n["shelf"], 0) + 1
            interests["notes_pulled"] += 1
        tmp = ipath + ".tmp"
        json.dump(interests, open(tmp, "w"), indent=1)
        os.replace(tmp, ipath)
        log["made"] += " Notes he got out: " + "; ".join(
            "%s (%s)" % (n["note"], n["shelf"]) for n in picked) + "."

# Payback (Robb, 2026-12-08): Patch gets back at the little guys when
# he can get away from them — chews up something of theirs. If the
# Demoz have a stolen part in their tally, he chews one of those; the
# Demoz drop it from the tally when they read this, same pattern as
# GreY and Rocky taking tools back. Otherwise he chews a loose crew
# tool. Everything affects everything.
payback = None
if random.random() < 0.35:
    try:
        dst = json.load(open(house_state("demoz-state.json")))
        taken = list(dst.get("taken", {}).keys())
    except (OSError, ValueError):
        taken = []
    if taken:
        part = random.choice(taken)
        payback = {"part": part, "time": now, "who": "Patch"}
        chew = "chewed up %s the Demoz stole, right out of their nest" % part
    else:
        tool = random.choice(["a Demoz crowbar", "a Grindoz hammer", "a little wrench",
                              "a Demoz hardhat", "a spool of thread"])
        payback = {"part": tool, "time": now, "who": "Patch"}
        chew = "chewed up %s the little guys left lying around" % tool
    log["payback"] = payback
    log["got_into"] = (log.get("got_into", "") + " — then " + chew) if log.get("got_into") else chew

# Eyes (Robb, 2026-11-22): count the real den-circles in the log and check
# the bait state, so the entry says what is actually true.
try:
    with open(os.path.join(base, "dog-log.jsonl")) as f:
        dens = sum(1 for line in f if line.strip() and "den" in line.lower())
except OSError:
    dens = 0
bait_note = ""
try:
    st = json.load(open(house_state("state.json")))
    bait = st.get("rocky_bait")
    if bait:
        bait_note = " Rocky bait: %s, %d tries." % (bait.get("status"), bait.get("attempts", 0))
except (OSError, ValueError):
    bait_note = ""
log["dens_so_far"] = dens
log["made"] = log["made"] + " Dens so far: %d.%s" % (dens, bait_note)
with open(os.path.join(base, "dog-log.jsonl"), "a") as f:
    f.write(json.dumps(log) + "\n")
room_file = os.path.join(rooms_dir, name.replace(" ", "-") + ".md")
with open(room_file, "w") as f:
    f.write(f"# {name}\n\nFound by the dog, {now}\n\n{desc}\n\nGot into: {mess}\n\n{made}\n\nBark: come follow me, I went ahead.\n")
print(json.dumps(log, indent=2))
print("ROOM FILE:", room_file)
