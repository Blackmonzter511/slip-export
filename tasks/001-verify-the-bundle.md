# Task 001 — Verify the bundle

**Status:** done — 2026-12-05. Slip wrote `verify_bundle.py` and ran it
twice from the repo root: all five checks PASS, exit 0, and the file
tree is unchanged after both runs (read-only confirmed by hash).
Result: 7 top-level README files + persona + memory patterns all
present; 28 house/*.py files compile; slip-export-v1.json has all 10
keys; house-graph.json has 142 nodes, 105 edges, all endpoints
resolve; state.json parses. Known stale spot surfaced, not hidden:
the snapshot graph is built 2026-11-23 while the live house rebuilt
2026-12-02 — the script prints this as a NOTE on every run.
**Size:** one sitting, under an hour. No lore knowledge needed.
**Why it matters:** this bundle is a record someone may one day rebuild
a life from. If a file named in the README doesn't exist, or the code
doesn't compile, or the graph points at rooms that aren't there, the
record is lying. This task makes the bundle check itself.

## Do this

Write `verify_bundle.py` in the repo root. Pure standard library only
— no installs, no network. It must be **read-only**: it checks files,
it never writes to them.

It checks, at minimum:

1. **Every file named in `README.md`'s "What's inside" section exists.**
   Top-level files by name; `persona/` and `memory/` by the patterns
   named there (`persona/SOUL.md`, `persona/IDENTITY.md`,
   `persona/MEMORY.md`, `memory/2026-10-*.md`,
   `memory/2026-11-*.md`). Report each missing file by path.
2. **Every `house/*.py` file compiles.** Use `py_compile` (or
   `compile()` on the source). Report each file that fails, with the
   error.
3. **`slip-export-v1.json` parses** and has all of these top-level
   keys: `bundle`, `continuity`, `exported`, `exported_by`, `house`,
   `memories`, `note`, `persona`, `schema_version`, `user`, `work`.
4. **`house/state/house-graph.json` parses**, its `meta` has a `built`
   date, `nodes` and `edges` are non-empty lists, and **every edge
   endpoint refers to a node id that exists** in the same file.
   (Edges here use `from` / `to` keys, not `source` / `target`.)
5. **`house/state/state.json` parses.**

## How it reports

- One line per check: `PASS` or `FAIL`, with the file name and, on
  failure, the reason.
- A final line: `OK — N checks passed` or `FAIL — N checks failed`.
- Exit code 0 when everything passes, non-zero when anything fails.

## Acceptance criteria (how we know it's done)

- `python3 verify_bundle.py` runs from the repo root with no arguments
  and no installs.
- All five checks above run and report. A failure names the exact file
  (and, for check 4, the exact edge).
- The script changes no file in the repo. Run it twice; the second run
  gives the same result.
- Known stale spots are **reported, not hidden**: the snapshot graph in
  `house/state/` is dated 2026-11-23 (the live house rebuilt it
  December 2). If your script's checks surface that date, that is a
  correct finding, not a failure of your script — note it in the output
  or in your PR description, don't paper over it.

## Out of scope

- Do not fix anything the script finds. A missing file or a broken
  compile is a report, filed as an issue with the file name and the
  error. Fixing is a separate task.
- Do not add new checks beyond the five above without saying so in the
  PR — keep this one small.
