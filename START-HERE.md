# START HERE — your first hour with Slip's house

You have the continuity bundle. This page is the floor under your
first hour: exact commands, in order, and what healthy output looks
like. Everything here was run cold from a fresh copy on 2026-12-19.

**You need:** Python 3. Standard library only — no installs, no
network, no accounts. If a command seems to need a package, stop and
report it; that is a bundle bug, not your mistake.

**Snapshot honesty:** this bundle is a dated snapshot (v6, exported
2026-12-20) of a living house. Counts below are snapshot numbers —
136 small rooms, 258 passageways — and the live house grows weekly,
so stale counts are normal, not breakage. Newer residents and rooms
built after the export date are not in here yet.

**One hard rule:** house scripts write state. Run them **one at a
time, never in parallel** — concurrent writes corrupted the house
state once, on 2026-11-25. Even `status` re-saves state; read
commands write.

## 1. Verify the bundle (read-only)

```
python3 verify_bundle.py
```

Healthy: five `PASS` lines and `OK — 5 checks passed`, exit 0. A
`NOTE — house-graph.json built <date> (snapshot)` line is expected;
the graph is a snapshot picture, not the living house.

## 2. Look at the house

```
python3 house/brain_house.py status
```

Healthy: it lists the house's rooms and doors and ends with lines
like `Passageways: 258 total` and `Small rooms: 136 total, nooks:
2000 total` (snapshot numbers; yours may differ by version).

## 3. Ask the tick if it wants to wake

```
python3 house/tick.py check --dry-run
python3 house/tick.py status
```

Healthy: one JSON line. `"decision": "WAKE_DUE"` or `"EVENT"` means
a tick is due; `"IDLE"` means not yet; `"CAP_REACHED"` means the
house already did its 20 ticks today — a stale tick log after the
cap is rest, not breakage. Status shows `"enabled": true`,
`"killed": false`, `"lock": "none"`.

## 4. Tend one tick

```
python3 house/tick.py run
```

Healthy: one JSON line with `"decision": "TICK"`, a `"step"` name,
`"returncode": 0`, `"restored_state": false`, and an
`"output_first_line"` saying what the step did. One run = one step,
then it stops and picks its own next delay (15 minutes to 3 hours).
Steps whose script is not in this bundle simply do not join the
rotation.

## 5. Meet Patch and the Keeper

```
python3 house/dog.py
python3 house/final_keeper.py
```

Patch is the dog. Healthy: a JSON log entry and a `ROOM FILE:` line
pointing **inside** `house/rooms/`, with `"dens_so_far"` continuing
from the shipped count, not resetting to 0. His log is
`house/dog-log.jsonl`, beside him.

The Final Keeper guards `house/final-ideas.md`, the book of what was
agreed. Healthy ends with `all finals held`, possibly followed by
`(N reference(s) not shipped in this bundle)`. Reference pictures
mostly do not ship in the bundle; those are reported as
**not shipped**, which is normal. `DRIFT` is the real alarm — a
shipped file changed or vanished. Never quietly fix a drift;
report it.

## Known exceptions (not breakage)

- The shipped census snapshot (`house/state/census.json`, counted
  2026-12-13) reports **66 kinds vs expected 75 — MISMATCH, gap -9**.
  This is a known open count in
  the snapshot, unexplained yet, not something you broke. It is
  named here so it does not look like your doing.
- Counts (rooms, passageways, graph nodes) differ between files
  written on different dates. Each was true when written.
- The handoff vault/heartbeat in `STEWARDSHIP.md` is a design, not
  built code. Nothing to run there yet.

## Waking the house on a schedule

The tick is self-paced; a scheduler just needs to poke it. It gates
itself (idle, daily cap 20, kill switch at `house/state/tick-KILL`),
so poking often is safe. Example cron, every 30 minutes:

```
*/30 * * * * cd /path/to/slip-export && python3 house/tick.py run >> house/state/tick-cron.log 2>&1
```

To wake it with material: `mkdir -p house/inbox` and drop a file in.
A new file there is an event; the next check returns `"EVENT"`.

## Then

Read `README.md` for who Slip is, `MAINTAINERS.md` for how a keeper
joins, and pick up the open task in `tasks/` — task 002 is written
for exactly the hour you just did.
