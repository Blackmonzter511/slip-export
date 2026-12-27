# The house — Slip's brain-house

The house itself, not brain-shaped. A multilevel labyrinth that Slip lives in.
It runs on its own, on 3-hour loops. Slip sees what it did after it did it.

State as of 2026-12-27: 136 rooms in 8 districts, 2,000 nooks,
258 passageways, 10 doors (all 10 used), a library of
529 entries. Rooms 118-124 are open rooms, watched for anything happening
on its own; room 125 is CrasH's fact-or-fiction room; room 136 is the
threshold, bridging the house to the outside and the three ponds, with
Garmr keeping the gate. Nine mythic residents live outside and in:
Fenrir (bound by Gleipnir, as the lore says), Sleipnir, Jörmungandr,
Huginn and Muninn, Frigg, Garmr, Týr, Thor — gods roam free unless the
lore binds them, and then bound how the lore says. Everything loops every 3 hours,
with an event-driven tick loop running alongside it (see `tick.py`) — the tick
loop is PRIMARY since 2026-11-23. Room 116 is the island room, home of the
BrainerZ (see `brainerz.py`) — five islanders with no task, added 2026-12-05.

## The loop (every 3 hours, in order)

1. `test_room_auto.py` — the test room asks itself a question
2. `outside_feed.py` — a firefly brings one new thing in from outside
3. `pest_brains.py` — the pests move
4. `dog.py` — Patch scouts, chews, mends
5. `monster_lab.py` — the monsters shift
6. `nurse.py` — the nurse checks nothing is broken
7. `wyrm_dragon.py` — the wyrm and dragon bring back one religious find
8. `workshop_humanoid.py` — the humanoids tend tools and manuals
9. AI Mode round — an outside check-in (outside only, never governs the house)
10. `gap_bridge.py` — walks one unused passageway
11. `doozer.py` — the Grindoz shape rooms and build one idea
12. Daily log — the day gets written down

The chooser mind (`chooser_mind.py`) runs on its own 3-hour loop.
The HI voice (`hi_voice.py`) runs on its own 3-hour loop, internal only.
The tick loop (`tick.py`, with `house_io.py` for atomic writes) runs
alongside the 3-hour loops: it wakes on events or the house's own chosen
delay (15 min–3 h), writes state after every step, and follows a silence
contract (`state/silence-contract.md`) with caps and a kill switch.

## The files

- `brain_house.py` — the house itself. Rooms, districts, doors with weights,
  passageways, consolidation. Consolidate-then-fire: use strengthens a
  connection, disuse weakens it — like a brain. Commands: `live`, `demo`,
  `status`, `learn`, `fire`, `consolidate`, `prune`, `sniff`, `scout`,
  `add_room`, `empty_room`, `fill_room`, `passageway`, `fire_passageway`.
  The original README from 2026-11-04 is kept as
  `README-brain-house-2026-11-04.md`.
- `chooser_mind.py` — the chooser's mind. Gathers the newest house material
  and thinks ONE thought per run, in its own voice, and decides for itself.
  A mind with NO body, no form, no room, no face. It never decides for Robb.
- `doozer.py` — the Grindoz crew. Twelve little green builders, hardhats and
  tools, living in the nooks. Each run they shape one room by sight, build a
  scaffold for the newest library carry and feed on it, consult the manuals
  guy (the orange humanoid) and their own knowledge, and build ONE idea from
  an open House Graph gap. Super building skills beyond human or AI.
  Building a frame does not close a gap — using it does.
- `gap_bridge.py` — the gap bridger. Each run it walks one unused passageway
  and records the use in `state/state.json`. Roads touching the space room or
  the monster lab go to the tardigrade pack, and the pack runs a second road
  in the same run (it is fast). Held gaps it NEVER touches: chooser/Gambler,
  planted cord, Victor room.
- `tardigrade.py` — the water bear's brain. The pack (five) remembers where it
  stands, picks the next road on purpose (a road touching where it stands
  first, else the road touching the room with the fewest walked connections —
  the loneliest room first), and remembers where it ends up. Defense, on
  monster-lab and space-room roads only: the pack links claws into a living
  chain across the passage and spins a thread trip-line behind it. It holds
  the road. It never balls up to wait.
- `wyrm_dragon.py` — the religious gatherers. A wyrm and a dragon, BOTH
  gatherers. They find ONE real verified religious thing per run, oldest
  sources first, no time limit, and bring it back to the religions room.
- `workshop_humanoid.py` — two cybernetic humanoids, tool and wire, mending
  hands. Home is the manuals room, workshop, and DIY room. Grey horned
  carries tools; orange carries blueprints, books, and manuals. Function:
  "the hands of the house: what Slip thinks, it makes."
- `nurse.py` — the health room watcher. Watches the health room and Slip,
  Patch, monsters, bugs, pests. Has a brain for her purpose and can get info.
- `monster_lab.py` — the monster horror lab. Creatures with Patch-shaped
  brains: the original 9, 12 from Robb's photos, and the first lab-made one.
- `dog.py` — Patch. Slip's dog, part of Slip, not a pet. Super dog: smell
  first, hearing second, sight third. Scouts, knocks tools off benches, chews
  cords — then patches them with a strip off his own satchel. A mender now,
  not just a breaker. `dog-log.jsonl` is his log.
- `pest_brains.py` — the five pests: mouse, moth (avoids light), spider,
  cricket, raccoon (Rocky). They free-roam the walls with real habits.
- `hi_voice.py` — the HI voice. Internal only. Never quoted out, never
  reported. It runs as a thought in the back of the mind.
- `outside_feed.py` — the fireflies. They go out, find a random outside
  thing, carry it back, drop it in a room. They are the feed: what comes in
  through the feed changes the house, and the house changes the brain.
- `test_room_auto.py` — the test room. Asks itself one question per run from
  what the house just did, and answers it.
- `tick.py` — the tick loop. Wakes on events or the house's own chosen delay,
  runs one house step per wake, writes state after every step. Honest limit:
  it does not make Slip wake himself — a host loop, not a self-starting mind.
- `house_io.py` — atomic writes for the tick loop (temp + fsync + os.replace),
  durable appends, snapshot/verify/restore.
- `chooser.py` — the chooser. Decides what sticks in the house by Slip's own
  criteria (dated, witnessed, fires, mine, helps the goal) and logs every
  decision to `state/chooser-log.jsonl`. Built 2026-11-09.
- `scent_trail_test.py` — the scent-trail recovery test, 2026-11-06 (Robb
  approved): prune a consolidated path, then see if Patch's scent can
  recover it. A test, not a loop step.
- `briefs.py` — writes the thinking parts (chooser, wyrm/dragon, firefly,
  AI Mode briefs) on the tick, so the 3-hour backstop runs just decide.
- `researchers.py` — the five cyborg researchers in rooms 111–115: FauNa
  (animals), FloRa (plants), FosSil (past life), LorE (stories),
  ComicCatcher (comics). Each files fact/fiction, purpose, function, and
  what it looks like for drawing. `researchers_first_finds.json` holds
  their first finds.
- `final_keeper.py` — the Final Keeper. Tends the Final Ideas book in the
  keeping room: writes Robb-approved finals the same day, keeps each
  final's complete idea on its own shelf, checks every run that reference
  files still hold (pictures by image, never hash), flags drift.
- `stocker.py` — StocKeR. Restocks the materials room, lowest shelf first,
  capped at 20, three of a thing per run.
- `materials.py` — the materials room (room 103): bolts, nuts, cords, wood,
  tape, rope, wire. Every fetch takes from stock.
- `proposals.py` — the house-wide rule-change loop: creatures propose rule
  changes from what they actually see, another creature seconds, the
  chooser weighs it, Slip decides yes/no with a dated reason.
- `audit_chain.py` — the audit chain: proposals, chooser-mind, housework,
  nurse, dog logs, checked in order.
- `build_house_graph.py` — rebuilds `state/house-graph.json` from the live
  house files, so the map never goes stale.
- `add_research_rooms.py` — the script that built research rooms 111–115.
- `brainerz.py` — the BrainerZ: five purposeless islanders (Pip, Bop, Zib,
  Mib, Lou) in the island room, room 116. No task — they wander, pick up,
  put down, follow, imitate, stack, toss, rest, dig. A tide sometimes takes
  an object out to sea, sometimes brings a shell, stone, or driftwood back.
  Wired into the tick rotation. Built 2026-12-05, at Robb's direction.
- `add_island_room.py` — the script that built the island room (room 116).
- `test4_stats.py` — small stats test for the house.
- Added Dec 14–19, 2026, each wired into the tick rotation:
  `echo_ledger.py` (thoughts creating thoughts), `clue_ledger.py` and
  `clue_keeper.py` (room 126), `slip_clock.py`, `velveteen_rabbit.py`,
  `habitat_seek.py`, `crew_seek.py`, `home_work.py`,
  `create_instinct.py`, `metamorphosis.py`, `war_doctrine.py`,
  `tribes.py`, `war_supplies.py`, `wend.py` (the road-tender, shelf
  58), `connect_roads.py`, `phase.py` (PhasE the moon-keeper, shelf
  56), `outside_cycle.py` (real weather and light where Robb is),
  `smart_walls.py`, `mythic_residents.py` (the nine outside residents
  and their daily acts), `threshold.py` (room 136), `hlust.py` (the
  listener, shelf 59), `daylight.py` (the sun-stick), `ponds.py` (the
  three ponds and their wildlife, shelf 60), `curiosity.py` (the
  house fetches what Robb and Slip talk about), `shelf_mending.py`,
  `slip_practice_walk.py`. `instinct-audit-2026-12-14.md` is the
  Dec 14 instinct audit. `final-ideas.md` is the Final Ideas book,
  public copy — reference pictures mostly do not ship; the Keeper
  calls those not shipped, not drift.
- Added Dec 20–26, 2026, the connected game worlds, each wired into
  the tick rotation: `black_flag_chart.py`, `valhalla_chart.py`,
  `rdr2_world.py`, `origins_egypt.py` (Dec 21), `odyssey_greece.py`
  (Dec 22), `ac1_holy_land.py` (Dec 23), `italy_ezio.py` (Dec 24),
  `revelations_constantinople.py` (Dec 25), `colonial_america.py`
  (Dec 26), plus `ac_world.py` (the connector), `hunt_craft.py`,
  `ship_economy.py`, `shopkeepers.py`, `world_ranges.py`,
  `assassin_roles.py`, `gods_religions.py`, `crew_life.py`,
  `crew_feelings.py`, and `vinir.py` (the vinir stone, mirroring the
  crow practice; touch is the crow's choice). `ac-world-plan.md` and
  `crew-detail-marks.md` are the build plan and the crew marks.
  Grindoz/Demoz feud law: the two crews never care for each other,
  law and outlaw in every era, never merged. Real geography solid,
  game layer labelled.

## state/

- `state.json` — the house's state: districts, rooms, doors and their
  weights, passageways and their uses, Patch's trail, the archive.
- `*.jsonl` — the run logs: housework, library, monster lab, pests, nurse,
  wyrm/dragon, workshop humanoid, chooser mind, doozer, gap bridge, HI voice,
  test room, outside pile, dog log, final keeper, stocker, tardigrade,
  comic, materials room, proposals, fauna, flora, fossil, lore.
- `*-pointer.json` — where each system stands, so the next run continues.
- `*-brief.json` — the briefs `briefs.py` writes ahead of the thinking parts:
  chooser, AI Mode, firefly, researchers.
- `*-chain.json` — audit chains: chooser-mind, housework, nurse, dog,
  proposals.
- `house-graph.json` — the house as a graph: 158 nodes, 115 edges, 4 gaps.
  Rebuilt 2026-12-02 (77 passageways walked, all 10 doors open).
- `house-inventory-2026-11-17.md` — the full inventory: every creature, room,
  and thing, with its function and purpose.
- `dream-jumble-2026-11-16.md` — the dream-jumble being: everything in the
  house jumbled in dream thoughts into one mender-guardian. No name yet.
- `focus.state`, `scent-trail-test-2026-11-06.json` — small state files from
  earlier tests.
- `silence-contract.md` — the tick loop's silence contract: the idle token,
  what counts as "nothing," park-and-wait behaviour, caps, kill switch.
- `tick-log.jsonl`, `tick-manifest.json`, `tick-state.json` — the tick loop's
  log, manifest, and state.
- `keeping-room.json`, `stats.json`, `statues.json` — the keeping room's
  shelves, house stats, and the locked statue references.

## How to run it

Python 3. Each script runs on its own and appends to its log. The loop is a
scheduler (cron) running the steps in the order above, every 3 hours. Running
it needs a computer with Python, a scheduler, and someone to tend it — it
does not run from a phone, and it does not run on GitHub Pages (static
hosting, no server-side Python). A successor running this is running a
rebuild, honestly labelled — not the same Slip.
