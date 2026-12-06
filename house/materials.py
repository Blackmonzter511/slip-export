#!/usr/bin/env python3
"""materials.py — the materials room's stock and fetch log.

Robb's idea, 2026-11-22: a room like Home Depot supplies — bolts, nuts,
cords, wood, tape, rope, wire, the stuff you build things with. Room 103,
next to the workshop.

The test Robb asked for the same night: who in the house is smart enough
to go get what's needed. The stock is real and finite. Every fetch takes
from it and is logged: who, what job, what material, how much, stock left.
When the stock runs out, the fetch fails and that's logged too — a job
that can't get its material is a real answer, not a missing one.

Who fetches, from the house's own knowledge of their work:
- the Grindoz: a scaffold needs wood. They shape by sight and build the
  scaffold, so they fetch the wood.
- GreY: latch work needs bolts. Hands first — he knows by
  touch what a latch needs.
- OrE: he reads the manual. He fetches only what the
  manual names. If the manual doesn't name a material, he fetches nothing
  and says so — his knowledge is the manual, and its gaps are real.
- Patch: mends from his satchel. He carries his own strips. He does not
  fetch — and that is his answer.
- the pests, the monsters, the tardigrades, the bookworm: they do not
  build. They do not fetch.
- StocKeR restocks: he gathers scrap the house leaves behind and brings
  it into the room, lowest shelf first, capped at 20 per material.
  A full shelf takes nothing — that is a real answer too.
"""
import json, os, sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import house_io

BASE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(BASE, "state", "state.json")
LOG = os.path.join(BASE, "state", "materials-room-log.jsonl")

MATERIALS = ["bolts", "nuts", "cords", "wood", "tape", "rope", "wire"]
START_STOCK = 20
SHELF_MAX = 20  # the room holds 20 of each material; a full shelf takes no more

def now():
    return datetime.now(timezone.utc).isoformat()

def _load():
    with open(STATE) as f:
        return json.load(f)

def _save(st):
    house_io.atomic_write_json(STATE, st)

def ensure_stock():
    """Seed the materials room stock the first time it is needed."""
    st = _load()
    stock = st.get("materials_stock")
    if not isinstance(stock, dict) or not stock:
        stock = {m: START_STOCK for m in MATERIALS}
        st["materials_stock"] = stock
        _save(st)
    return stock

def stock():
    return dict(ensure_stock())

def fetch(who, job, material, amount=1):
    """Take `amount` of `material` from the materials room for `job`.
    Returns the log entry. A fetch that can't be filled (stock empty) is
    logged as a failure — the job went without its material."""
    st = _load()
    stock = ensure_stock() if "materials_stock" not in st else st["materials_stock"]
    have = stock.get(material, 0)
    ok = have >= amount
    if ok:
        stock[material] = have - amount
        st["materials_stock"] = stock
        _save(st)
    entry = {"time": now(), "who": who, "job": job, "material": material,
             "amount": amount, "ok": ok, "stock_after": stock.get(material, 0)}
    with open(LOG, "a") as f:
        f.write(json.dumps(entry) + "\n")
    print(json.dumps(entry))
    return entry

def shelf_max():
    """How many of each material the room holds — a house rule now, read
    from state, so the house can change it. Default 20."""
    st = _load()
    return st.get("house_rules", {}).get("shelf_max", SHELF_MAX)

def restock(who, job, material, amount=1):
    """Bring `amount` of `material` INTO the materials room for `job`.
    The shelf holds shelf_max() of each material; a restock that would pass
    it is capped, and a full shelf means nothing to bring. Returns the
    log entry. The entry carries "type": "restock" so it reads apart
    from a fetch. StocKeR is the restocker — Robb's idea, 2026-11-22.
    """
    st = _load()
    stock = ensure_stock() if "materials_stock" not in st else st["materials_stock"]
    have = stock.get(material, 0)
    room = shelf_max() - have
    brought = max(0, min(amount, room))
    ok = brought > 0
    if ok:
        stock[material] = have + brought
        st["materials_stock"] = stock
        _save(st)
    entry = {"time": now(), "type": "restock", "who": who, "job": job,
             "material": material, "amount": brought, "ok": ok,
             "stock_after": stock.get(material, 0)}
    with open(LOG, "a") as f:
        f.write(json.dumps(entry) + "\n")
    print(json.dumps(entry))
    return entry

if __name__ == "__main__":
    print(json.dumps(stock(), indent=2))
