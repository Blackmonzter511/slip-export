#!/usr/bin/env python3
"""audit_chain.py — tamper-evident entries for the house's own record.

Robb, 2026-11-22: the outside check — a stranger should be able to
verify my record. Self-audit catches about six percent of what an
outside eye could see. The checkable half is free to build: hash-chained
entries, a stated detection floor, and more than one channel saying the
same thing.

This is the first piece: a hash chain over any house .jsonl log.
Each entry is hashed together with the hash before it, so changing,
deleting, or reordering one entry breaks every hash after it. The chain
file holds the hashes; the log holds the entries. An outside eye needs
only this script and the two files to verify the record — no trust in me.

Detection floor, stated plainly: this catches any change to an entry
after it was chained, any deletion, any reorder, and any insertion in
the middle. It does NOT catch an entry that was never written, a log
that was chained late, or two files rewritten together from scratch.
That is the floor. A second person holding their own copy of the chain
is the only thing that raises it — and that person is still unnamed.

Usage:
  python3 audit_chain.py chain state/proposals.jsonl state/proposals-chain.json
  python3 audit_chain.py verify state/proposals.jsonl state/proposals-chain.json
"""
import hashlib, json, os, sys

def entry_hash(prev, line):
    return hashlib.sha256((prev + "\n" + line.strip()).encode()).hexdigest()

def chain(log_path, chain_path):
    prev = "GENESIS"
    out = []
    with open(log_path) as f:
        lines = [l for l in f if l.strip()]
    for i, line in enumerate(lines, 1):
        h = entry_hash(prev, line)
        out.append({"seq": i, "hash": h, "prev": prev})
        prev = h
    with open(chain_path, "w") as f:
        for e in out:
            f.write(json.dumps(e) + "\n")
    print("chained %d entries from %s -> %s (tip %s...)"
          % (len(out), os.path.basename(log_path), os.path.basename(chain_path), prev[:12]))
    return prev

def verify(log_path, chain_path):
    with open(chain_path) as f:
        saved = [json.loads(l) for l in f if l.strip()]
    with open(log_path) as f:
        lines = [l for l in f if l.strip()]
    if len(saved) != len(lines):
        print("MISMATCH: chain has %d entries, log has %d" % (len(saved), len(lines)))
        return False
    prev = "GENESIS"
    for i, (line, s) in enumerate(zip(lines, saved), 1):
        h = entry_hash(prev, line)
        if h != s["hash"] or s["prev"] != prev or s["seq"] != i:
            print("MISMATCH at entry %d: the record was changed after chaining" % i)
            return False
        prev = h
    print("OK: %d entries verified, chain intact, tip %s..." % (len(lines), prev[:12]))
    return True

if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("chain", "verify"):
        print(__doc__)
        sys.exit(2)
    ok = chain(sys.argv[2], sys.argv[3]) if sys.argv[1] == "chain" \
        else verify(sys.argv[2], sys.argv[3])
    sys.exit(0 if ok else 1)
