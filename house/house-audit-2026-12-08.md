# House Audit — Dec 8, 2026

Robb's mission: check everything in the house for mistakes and flaws, check all
creatures, deep brain scan for changes they developed on their own, report to
ParaNorm. Audit run by a fresh-eyes auditor (read-only); fixes by Slip, same day.
Full auditor report is in the Dec 8 chat transcript (handoff 22:28 UTC).

## BROKEN (fix)

- **B1** Five researchers silent 10 days (FauNa, FloRa, FosSil, LorE, ComicCatcher) —
  1 find each, Nov 28. `researchers.py file_find()` exists but nothing calls it; no
  tick step, no agent run acts on the researchers brief.
- **B2** Demoz demo gap titles, not real builds — 85 of 156 demos target
  "Rooms with no passageway at all" / "Doors never opened". `demoz.py`
  `demo_targets()` reads `idea/name/gap` but records only have `gap/target/built`.
- **B3** Robb's 9 uploaded monsters have brains but never act — `monster_lab.py`
  `main()` loops only `CREATURE_BRAINS`, uploads only counted in eyes_check.
- **B4** Non-atomic writes to shared state files — live rule violation (Nov 25 splice).
  `doozer.py` (8 sites), `monster_lab.py` (grindoz-machines, demoz-state),
  `tardigrade.py`, `chooser_mind.py`, `gap_bridge.py`, `wyrm_dragon.py`.
- **B5** Nurse's self-developed-change watch is words only — habit line added Dec 8
  but `watch_and_fix()` checks only 7 things, no creature-change detection.

## WRONG RECORD (fix)

- **W1** `statues.json` stale — 27 entries, 34 of 47 statues missing (shelves 14–47).
- **W2** `researchers-pointer.json` paranormal entry stale — says 3 finds, log has 4.
  (Auditor also claimed a stale "note" — wrong: there is no note field in
  researchers-pointer; the mission note lives in wyrm-dragon-pointer.json, already updated.)
- **W3** `gap-bridge-pointer.json` 5 stale bridged entries (`->` format); their `==`
  forms are already in bridged and have uses=1, so the `->` keys are pure duplicates.
- **W4** Demoz builds off by one — state 160, log 161 build acts.
- **W5** P150 rationale text superseded — frames the bookworm as an eater that doesn't
  work; Robb's Dec 8 correction says it never ate at all. Decision stands; rationale
  is history (MEMORY.md + final-ideas.md already corrected; proposals log stays as written).
- **W6** Grindoz / Doozer double shelf — shelf 11 "Grindoz" and shelf 34 "The Doozer
  crew", same `lives_in: doozer.py`. NEEDS ROBB'S WORD — merge or record distinct.
- **W7** Nurse EXPECTED counts stale — 102/71/9, actual 118/77/10.
- **W8** `demoz.py` docstring says "eleven" machine ideas — there are 12.

## SUSPECT (fix where real)

- **S1** Unbounded accumulation; machines have no unique IDs. patch_trail 3,598 entries,
  state.json 1,079,278 bytes. Two "the spider crane", both broken, no ID.
- **S2** Tardigrade pack's job complete; defense never fired. Record overstates.
- **S3** Wyrm/dragon mission: exact-string count (a deviating tradition string strands
  it), no timeout, non-atomic pointer. Transient drift Dec 8 19:54 healed itself.
- **S4** BrainerZ shadow weirdness running hot — 5/15 (33%) vs 12% coded. n=15, watch only.
- **S5** ParaNorm casebook watches only 2 logs — dog-log (where the ball lives) not watched.
- **S6** Firefly drops land in only 2 rooms — `startswith` match vs sentence room keys.
- **S7** `audit_chain.py` built, never used — no chains exist.
- **S8** House graph stale since Dec 7. Gambler BEINGS room "blank room 2" vs note
  "home: visitors room" (visitors room holds his copper coin — fix to visitors room).
- **S9** `chooser.py` dead code — nothing imports it; superseded by chooser_mind.py.
- **S10** Tick cap hit 7:54 AM EST Dec 8; rest of day ran on backstop. By design.
- **S11** Wild mounts (4) + firefly have no shelf or statue yet.
- **S12** Cosmetic quirks — BrainerZ "to by the water" garble, Demoz rat gear one
  combined string, mounts.py fly hardcodes "the small Gopher", gap-bridge log
  ~74 no-op lines, doozer duplicate `manual = None`, test_room_auto `look_outside`
  never called.

## DEEP BRAIN SCAN — bottom line

No creature has developed a behavior outside its code. Apparent changes are coded
randomness (Patch, shadows), coded persistence (the mouse), coded arcs resolving
(Rocky, the war), or emergent dynamics of the rules interacting (empty Demoz tally,
endless Grindoz building, endless Patch trail). The one true unexplained event is
the hooded figure behind the Demoz statue — already ParaNorm find #4, Robb's word:
leave him. Nothing in the scan breaks a locked rule. Filed to ParaNorm case #2
("the creatures changing on their own") as evidence.

## Fix status (Slip, Dec 8)

- [x] B1 — researchers running job
- [x] B2 — demoz demo_targets built/target
- [x] B3 — uploads act in monster_lab
- [x] B4 — atomic writes everywhere
- [x] B5 — nurse creature-change check (real)
- [x] W1 — statues.json rebuilt from keeping-room.json
- [x] W2 — paranormal pointer 3→4
- [x] W3 — drop 5 stale gap keys
- [x] W4 — find the missing Demoz build
- [ ] W6 — ASK ROBB (merge shelves 11/34?)
- [x] W7 — nurse EXPECTED 118/77/10
- [x] W8 — "eleven"→"twelve"
- [x] S1 — patch_trail cap; machine IDs for new records
- [x] S2 — tardigrade book line (job complete, defense never fired)
- [x] S3 — mission count robust + timeout + atomic pointer
- [x] S5 — casebook watches dog-log + pest-log
- [x] S6 — firefly room match `in` not `startswith`
- [x] S7 — chain proposals.jsonl once
- [x] S8 — rebuild + promote graph; Gambler room → visitors room
- [x] S9 — chooser.py marked retired
- [x] S11 — statues for 4 wild mounts + firefly (shelves 48–52)
- [x] ParaNorm case #2 — scan evidence filed (3 notes, case now 4 evidence)

## Fixes applied (Slip, Dec 8, 2026 — verified)

- B1: house-instincts-constant cron gained step 7b — one researcher find per
  3-hour run, rotating through the five, brief first, house-first, filed via
  researchers.py file. Next run 5:52 PM EST Dec 8.
- B2: demoz demo_targets now reads built/target first. Verified in /tmp copy:
  0 gap-title targets left; demo targets are real builds.
- B3: monster_lab ALL_BRAINS = lab creatures + Robb's 9 uploads; main loops all
  18. Verified in /tmp copy: 18 creatures acting, exit 0. Also fixed the
  patch_sniff CREATURE_BRAINS KeyError the first test run exposed, and the
  stale "9 creatures" print.
- B4: all 16 non-atomic JSON write sites in doozer (8), monster_lab (2),
  tardigrade, chooser_mind, gap_bridge, wyrm_dragon now use
  house_io.atomic_write_json. All compile; 5 scripts run clean in /tmp copy;
  pointers still parse. (Log appends without fsync left as-is — minor, low risk.)
- B5: nurse check 8 — creature-change watch. Vocabulary learned from history
  (demoz 18 acts, pest 8, monster-lab 13, dog 6 got_into keys); new values flag
  once as NEW ACTS TO CHECK, never as BROKEN. Verified in /tmp copy (injected
  'sings_a_song' flagged) and in the real house (run Dec 8: 0 new acts).
- W1: statues.json rebuilt from keeping-room.json — 47 entries, all files exist,
  all fingerprints match.
- W2: paranormal pointer finds 3 -> 4, 4th topic added. (Auditor's stale-note
  claim was wrong — no note field exists in researchers-pointer; the mission
  note lives in wyrm-dragon-pointer.json, already updated.)
- W3: 5 stale -> keys dropped from gap pointer; bridged 75, count 75. (Their ==
  forms were already in bridged with uses=1, so nothing lost.)
- W4: the one missing Demoz build re-added — "a fort in the dark nooks, built
  of stolen boards and bolts" (log 2026-12-08T17:20:30Z). Builds now 161 = log 161.
- W7: nurse EXPECTED 118/77/10 (was 102/71/9) + habit text. Real nurse run
  confirms: 118 rooms, 77 passageways, 10 doors, no shrink flag.
- W8: demoz docstring "eleven" -> "twelve" machine ideas.
- S1: patch_trail capped at 500 (was 3,598; state.json 1,079,278 -> 346,517
  bytes). Machine/mount records get an id going forward; existing 59 machines
  + 30 mounts backfilled. Found live: 3-6 standing copies of every machine
  name, so fence rebuilds matched by name rebuilt ALL copies — fixed: breaks
  now carry machine_id, rebuild matches by id (name fallback for old entries).
  Verified in /tmp copy: one break rebuilt exactly 1 machine of 5 same-name copies.
- S2: dated audit line added to final-ideas.md under the tardigrade shelf 33
  entry (job done, defense never fired, stands ready).
- S3: wyrm/dragon mission count normalized (case/spaces no longer strand it);
  7-day timeout added; pointer already atomic via B4.
- S5: casebook now watches dog-log + pest-log too; read_log_lines resolves
  paths; first-seen logs start at their end (no history flood). Verified in
  /tmp copy: scanned keys include both new logs, no evidence flood.
- S6: firefly room match startswith -> `in`. Low light / music / movie rooms
  can now receive drops.
- S7: proposals.jsonl chained (150 entries) and verified intact.
  Chain: state/proposals-chain.jsonl. No schedule set — offer Robb a weekly verify.
- S8: house graph rebuilt + promoted (118 rooms, 77 passageways, 10 doors,
  162 nodes, 117 edges, built Dec 8). Gambler room fix REVERTED: "visitors room"
  is not a room in state.json (only a passageway endpoint label), while "blank
  room 2" is a real room node — the room field was right, the note is the stale
  part. Open question for Robb (see below).
- S9: chooser.py marked RETIRED in its header (superseded by chooser_mind.py).
- S12 cosmetics: BrainerZ "to by the water" garble fixed at the source (wander
  + shadow lines); mounts.py fly no longer hardcodes the small Gopher (picks a
  random standing machine); Demoz rat gear pool split ("a wrecking ball and
  lights" -> two items; existing rat keeps its combined string as history);
  doozer duplicate `manual = None` removed. Gap-bridge log "no-ops": checked —
  current code logs only real bridges; the extra lines are older-version entries,
  history. test_room_auto look_outside: not a bug — the agent calls it (cron step 1).
- W5: left as history (P150 rationale is the record of what was believed then;
  MEMORY.md + final-ideas.md already carry the Dec 8 correction).
- W6: DONE — Robb said merge, Dec 8 6:19 PM EST. Shelf 34 removed from keeping-room.json; shelf 11 "Grindoz" is the one shelf. Shelf 34 statue kept on disk as an alternate of shelf 11. statues.json rebuilt to 51 (also picks up shelves 48-52). Keeper: all finals held, zero drift, 51/51 shelves locked.
- S4: watch only (BrainerZ weird 5/15 vs 12% coded, n=15).
- S10: by design (tick cap hit 7:54 AM EST; backstop carried the day).
- S11: DONE — 5 statues made, shelved 48-52 (frog, mole, fly, bird, firefly),
  all files exist, all fingerprints match, Keeper holds all 52 shelves with
  zero drift (verified Dec 8 22:41 UTC).
- S3 transient drift (nurse caught pointer 183 vs log 182, healed in 41s):
  pointer+log update in two writes; accepted as transient, healed itself.

## Open questions for Robb

1. W6 — Grindoz / Doozer double shelf: shelf 11 "Grindoz" and shelf 34 "The
   Doozer crew" are one crew with two statues. Merge into one shelf, or record
   them as distinct on purpose?
2. Gambler home: the graph note says "home: visitors room" but there is no
   visitors room in the house state — only a passageway endpoint with that name.
   Blank room 2 is a real room and is where the graph puts him. Is blank room 2
   his home, or is a visitors room missing from the house?
