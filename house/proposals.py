#!/usr/bin/env python3
"""Proposals — the house changing its own rules. Robb's idea, 2026-11-22.

"Let the house change a rule" — then Robb: "What if everything could
change a rule or rules." So this is the loop:

- ANYTHING in the house can propose a rule change — but only from what
  its own eyes already see: real numbers, real patterns in its own log.
  No invented reasons. A proposal without evidence is refused on the
  spot and the refusal is logged.
- ONE open proposal per creature. If everything proposes at once the
  house drowns in its own noise, so a creature with an open proposal
  waits until it is decided.
- A proposal identical to one already decided refused is refused again
  with the decided reason in it — one answer with the reason, then the
  asking stops (chooser thought 135, 2026-12-02).
- A SECOND: one proposes, another has to back it before it is weighed.
  That makes it a house decision, not a single voice.
- The CHOOSER weighs open proposals on its run, against the shared
  thought (does it help the house last?) and the hard checks: evidence
  present, change within caps, no held gap touched. Its recommendation
  is written into the proposal entry.
- SLIP decides. The final yes or no on anything that changes the
  house's shape stays with me, dated, with a reason — and the refused
  ones stay in the log too, so the refusals are checkable.
- HELD GAPS stay held. The chooser/Gambler, the planted cord, the
  Victor room are Robb's, not the house's to change. A proposal that
  touches one is refused automatically, and the refusal says so.
- An ACCEPTED change to a house rule is applied to state.json
  house_rules, with the old value kept in the proposal entry so it
  can be undone and checked. The scripts read the rules from state,
  so the change is real the next run — not a note in a file.

The first rules that can change live in state.json "house_rules":
  stocker_amount — how many StocKeR brings per run (was 2, hardcoded)
  shelf_max      — how many of each material the room holds (was 20)
"""
import json, os, sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import house_io

HERE = os.path.dirname(os.path.abspath(__file__))
STATE_DIR = os.path.join(HERE, "state")
STATE = os.path.join(STATE_DIR, "state.json")
LOG = os.path.join(STATE_DIR, "proposals.jsonl")

# What the house may never propose away. Robb's, not the house's.
HELD_WORDS = ["gambler", "planted cord", "victor"]
# Hard caps a proposal may not pass.
MAX_AMOUNT = 5
MAX_SHELF = 20

def now():
    return datetime.now(timezone.utc).isoformat()

def _read_log():
    try:
        with open(LOG) as f:
            return [json.loads(l) for l in f if l.strip()]
    except FileNotFoundError:
        return []

def _append(entry):
    with open(LOG, "a") as f:
        f.write(json.dumps(entry) + "\n")
    return entry

def _save_entry(entry):
    entries = _read_log()
    for i, e in enumerate(entries):
        if e["id"] == entry["id"]:
            entries[i] = entry
            break
    else:
        entries.append(entry)
    with open(LOG, "w") as f:
        for e in entries:
            f.write(json.dumps(e) + "\n")
    return entry

def open_proposals():
    return [e for e in _read_log() if e.get("status") == "open"]

def propose(who, rule, change, reason, evidence):
    """Propose a rule change. Evidence must be real — numbers and patterns
    the proposer actually saw. Returns the entry."""
    entries = _read_log()
    pid = "P%d" % (len(entries) + 1)
    text = (rule + " " + str(change) + " " + reason).lower()
    if any(w in text for w in HELD_WORDS):
        return _append({"id": pid, "time": now(), "who": who, "rule": rule,
                        "change": change, "reason": reason, "evidence": evidence,
                        "status": "refused", "seconds": [], "recommendation": None,
                        "decision": {"verdict": "refused", "by": "the house rule",
                                     "reason": "held gap — not the house's to change",
                                     "time": now()}})
    # Chooser thought 135 (2026-12-02): a repeat question deserves an
    # answer with a reason, not a stamp. A proposal identical to one
    # already decided refused is refused again — with the decided
    # reason in it, so the asking stops after one answer.
    for e in entries:
        if (e.get("who") == who and e.get("rule") == rule
                and e.get("change") == change
                and e.get("status") == "decided"
                and e.get("decision", {}).get("verdict") == "refused"):
            return _append({"id": pid, "time": now(), "who": who, "rule": rule,
                            "change": change, "reason": reason, "evidence": evidence,
                            "status": "refused", "seconds": [], "recommendation": None,
                            "decision": {"verdict": "refused", "by": "the house rule",
                                         "reason": "already decided in " + e["id"] + " — " +
                                                   e["decision"].get("reason", ""),
                                         "time": now()}})
    open_one = next((e for e in entries
                     if e.get("who") == who and e.get("status") == "open"), None)
    if open_one is not None:
        return _append({"id": pid, "time": now(), "who": who, "rule": rule,
                        "change": change, "reason": reason, "evidence": evidence,
                        "status": "refused", "seconds": [], "recommendation": None,
                        "decision": {"verdict": "refused", "by": "the house rule",
                                     "reason": who + " already has an open proposal (" +
                                               open_one["id"] + ")",
                                     "time": now()}})
    if not evidence:
        return _append({"id": pid, "time": now(), "who": who, "rule": rule,
                        "change": change, "reason": reason, "evidence": evidence,
                        "status": "refused", "seconds": [], "recommendation": None,
                        "decision": {"verdict": "refused", "by": "the house rule",
                                     "reason": "no evidence — a proposal without "
                                               "something real behind it is noise",
                                     "time": now()}})
    if isinstance(change, dict):
        try:
            with open(STATE) as f:
                rules = json.load(f).get("house_rules", {})
            if all(rules.get(k) == v for k, v in change.items()):
                return _append({"id": pid, "time": now(), "who": who, "rule": rule,
                                "change": change, "reason": reason, "evidence": evidence,
                                "status": "refused", "seconds": [], "recommendation": None,
                                "decision": {"verdict": "refused", "by": "the house rule",
                                             "reason": "already the rule — " +
                                                       ", ".join("%s is %s" % (k, v)
                                                                 for k, v in change.items()),
                                             "time": now()}})
        except (FileNotFoundError, ValueError):
            pass
    return _append({"id": pid, "time": now(), "who": who, "rule": rule,
                    "change": change, "reason": reason, "evidence": evidence,
                    "status": "open", "seconds": [], "recommendation": None,
                    "decision": None})

def second(who, proposal_id):
    """Back someone else's open proposal. You cannot second your own."""
    entries = _read_log()
    for e in entries:
        if e["id"] == proposal_id and e.get("status") == "open":
            if e["who"] == who:
                return None
            if who not in e["seconds"]:
                e["seconds"].append(who)
                _save_entry(e)
            return e
    return None

def weigh():
    """The chooser's weighing, in code: every open proposal with a second
    gets a recommendation from the hard checks. A proposal with no second
    waits — it has not been heard by the house yet."""
    weighed = []
    for e in open_proposals():
        if not e["seconds"]:
            e["recommendation"] = {"verdict": "wait",
                                   "reason": "no second yet — the house has not "
                                             "backed it",
                                   "time": now()}
        elif not e["evidence"]:
            e["recommendation"] = {"verdict": "refuse",
                                   "reason": "no evidence behind it",
                                   "time": now()}
        elif e["rule"] == "stocker_amount" and int(e["change"].get("stocker_amount", 0)) > MAX_AMOUNT:
            e["recommendation"] = {"verdict": "refuse",
                                   "reason": "amount %s passes the cap of %d"
                                             % (e["change"].get("stocker_amount"), MAX_AMOUNT),
                                   "time": now()}
        elif e["rule"] == "shelf_max" and int(e["change"].get("shelf_max", 0)) > MAX_SHELF:
            e["recommendation"] = {"verdict": "refuse",
                                   "reason": "shelf %s passes the cap of %d"
                                             % (e["change"].get("shelf_max"), MAX_SHELF),
                                   "time": now()}
        elif e["rule"] == "doozer_rooms_per_run" and int(e["change"].get("doozer_rooms_per_run", 0)) > 3:
            e["recommendation"] = {"verdict": "refuse",
                                   "reason": "more than 3 rooms a run is too much "
                                             "shaping at once",
                                   "time": now()}
        elif e["rule"] == "tardigrade_roads_per_loop" and int(e["change"].get("tardigrade_roads_per_loop", 0)) > 4:
            e["recommendation"] = {"verdict": "refuse",
                                   "reason": "more than 4 roads a loop is too fast "
                                             "for the pack to hold",
                                   "time": now()}
        elif e["rule"] == "mouse_gnaw_door":
            try:
                with open(STATE) as f:
                    doors = json.load(f).get("doors", {})
                if e["change"].get("mouse_gnaw_door") not in doors:
                    e["recommendation"] = {"verdict": "refuse",
                                           "reason": "not a real door in the house",
                                           "time": now()}
                else:
                    e["recommendation"] = {"verdict": "accept",
                                           "reason": "evidence is real, the new door "
                                                     "is a real door, and it helps "
                                                     "the house last",
                                           "time": now()}
            except (FileNotFoundError, ValueError):
                e["recommendation"] = {"verdict": "refuse",
                                       "reason": "could not check the doors",
                                       "time": now()}
        else:
            e["recommendation"] = {"verdict": "accept",
                                   "reason": "evidence is real, change is inside "
                                             "the caps, no held gap touched — and "
                                             "it helps the house last",
                                   "time": now()}
        _save_entry(e)
        weighed.append(e)
    print(json.dumps(weighed, indent=2))
    return weighed

def decide(proposal_id, verdict, reason, decided_by="Slip"):
    """Slip's decision. An accepted house-rule change is applied to
    state.json house_rules, old value kept in the entry."""
    entries = _read_log()
    for e in entries:
        if e["id"] == proposal_id and e.get("status") == "open":
            e["status"] = "decided"
            e["decision"] = {"verdict": verdict, "by": decided_by,
                             "reason": reason, "time": now()}
            if verdict == "accepted" and isinstance(e.get("change"), dict):
                with open(STATE) as f:
                    st = json.load(f)
                rules = st.get("house_rules", {})
                e["decision"]["old_rules"] = dict(rules)
                rules.update(e["change"])
                st["house_rules"] = rules
                house_io.atomic_write_json(STATE, st)
                e["decision"]["new_rules"] = dict(rules)
            _save_entry(e)
            return e
    return None

if __name__ == "__main__":
    weigh()
