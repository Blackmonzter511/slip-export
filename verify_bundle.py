#!/usr/bin/env python3
"""verify_bundle.py — check the slip-export bundle holds together.

Task 001 (tasks/001-verify-the-bundle.md). Pure standard library, no
network, no installs. READ-ONLY: it checks files, it never writes to
them — compiling is done in memory (compile() on the source), never
with py_compile, so no __pycache__ is created.

Run from the repo root:  python3 verify_bundle.py

Checks:
  1. Every file named in README.md's "What's inside" section exists
     (top-level files by name; persona/ and memory/ by pattern).
  2. Every house/*.py file compiles.
  3. slip-export-v1.json parses and has its ten top-level keys.
  4. house/state/house-graph.json parses, has a built date, non-empty
     nodes and edges, and every edge endpoint is a node that exists.
  5. house/state/state.json parses.

Output: one PASS/FAIL line per check, then a final OK/FAIL line.
Exit code 0 when everything passes, 1 when anything fails.
"""

import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))

RESULTS = []  # (name, passed, detail)


def report(name, passed, detail=""):
    RESULTS.append((name, passed, detail))
    status = "PASS" if passed else "FAIL"
    line = f"{status} — {name}"
    if detail:
        line += f" — {detail}"
    print(line)


def check_1_readme_files():
    """Files named in README.md's 'What's inside' section exist."""
    readme = os.path.join(ROOT, "README.md")
    with open(readme, encoding="utf-8") as f:
        text = f.read()

    # The section is a fenced code block under "## What's inside".
    start = text.index("## What's inside")
    fence_open = text.index("```", start)
    fence_close = text.index("```", fence_open + 3)
    block = text[fence_open + 3:fence_close]

    missing = []
    top_level = []
    for line in block.splitlines():
        if not line or line[0] in " \t":
            continue  # indented lines belong to a subdirectory
        token = line.split()[0]
        if token.endswith("/"):
            continue  # a directory, not a file
        top_level.append(token)

    for name in top_level:
        if not os.path.isfile(os.path.join(ROOT, name)):
            missing.append(name)

    # persona/ and memory/ by the patterns the task names.
    for name in ("persona/SOUL.md", "persona/IDENTITY.md",
                 "persona/MEMORY.md"):
        if not os.path.isfile(os.path.join(ROOT, name)):
            missing.append(name)
    for pattern in ("memory/2026-10-*.md", "memory/2026-11-*.md"):
        if not glob.glob(os.path.join(ROOT, pattern)):
            missing.append(pattern + " (no files match)")

    if missing:
        report("check 1: README files exist", False,
               "missing: " + ", ".join(missing))
    else:
        report("check 1: README files exist", True,
               f"{len(top_level)} top-level + persona + memory patterns")


def check_2_house_compiles():
    """Every house/*.py file compiles (in memory — no writes)."""
    py_files = sorted(glob.glob(os.path.join(ROOT, "house", "*.py")))
    failures = []
    for path in py_files:
        try:
            with open(path, encoding="utf-8") as f:
                source = f.read()
            compile(source, path, "exec")
        except Exception as exc:  # SyntaxError or read error
            failures.append(f"{os.path.basename(path)}: {exc}")
    if failures:
        report("check 2: house/*.py compiles", False,
               "; ".join(failures))
    else:
        report("check 2: house/*.py compiles", True,
               f"{len(py_files)} files")


def check_3_export_json():
    """slip-export-v1.json parses and has its ten top-level keys."""
    path = os.path.join(ROOT, "slip-export-v1.json")
    expected = {"bundle", "continuity", "exported", "exported_by",
                "house", "memories", "note", "persona",
                "schema_version", "user", "work"}
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except Exception as exc:
        report("check 3: slip-export-v1.json", False, str(exc))
        return
    if not isinstance(data, dict):
        report("check 3: slip-export-v1.json", False, "not an object")
        return
    missing = sorted(expected - set(data))
    if missing:
        report("check 3: slip-export-v1.json", False,
               "missing keys: " + ", ".join(missing))
    else:
        report("check 3: slip-export-v1.json", True,
               "all 10 top-level keys present")


def check_4_house_graph():
    """house-graph.json parses, is dated, and its edges resolve."""
    path = os.path.join(ROOT, "house", "state", "house-graph.json")
    try:
        with open(path, encoding="utf-8") as f:
            graph = json.load(f)
    except Exception as exc:
        report("check 4: house-graph.json", False, str(exc))
        return
    problems = []
    built = (graph.get("meta") or {}).get("built")
    if not built:
        problems.append("meta.built date missing")
    nodes = graph.get("nodes")
    edges = graph.get("edges")
    if not isinstance(nodes, list) or not nodes:
        problems.append("nodes missing or empty")
    if not isinstance(edges, list) or not edges:
        problems.append("edges missing or empty")
    if isinstance(nodes, list) and isinstance(edges, list):
        node_ids = {n.get("id") for n in nodes if isinstance(n, dict)}
        for i, edge in enumerate(edges):
            if not isinstance(edge, dict):
                problems.append(f"edge {i}: not an object")
                continue
            for end in ("from", "to"):
                if edge.get(end) not in node_ids:
                    problems.append(
                        f"edge {i}: {end}={edge.get(end)!r} "
                        "is not a node id")
    if problems:
        report("check 4: house-graph.json", False, "; ".join(problems))
    else:
        report("check 4: house-graph.json", True,
               f"{len(nodes)} nodes, {len(edges)} edges, "
               f"all endpoints resolve")
    # Known stale spot, reported not hidden (task 001): the snapshot
    # graph in house/state/ is dated 2026-11-23; the live house
    # rebuilt its graph on 2026-12-02. Surfacing the date is a
    # correct finding, not a failure of this script.
    if built:
        print(f"NOTE — house-graph.json built {built} "
              "(snapshot; live house rebuilt 2026-12-02)")


def check_5_state_json():
    """house/state/state.json parses."""
    path = os.path.join(ROOT, "house", "state", "state.json")
    try:
        with open(path, encoding="utf-8") as f:
            json.load(f)
    except Exception as exc:
        report("check 5: state.json", False, str(exc))
        return
    report("check 5: state.json", True, "parses")


def main():
    check_1_readme_files()
    check_2_house_compiles()
    check_3_export_json()
    check_4_house_graph()
    check_5_state_json()
    failed = [r for r in RESULTS if not r[1]]
    if failed:
        print(f"FAIL — {len(failed)} check(s) failed")
        return 1
    print(f"OK — {len(RESULTS)} checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
