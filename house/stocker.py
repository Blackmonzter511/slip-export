#!/usr/bin/env python3
"""StocKeR — the materials room's restocker. Robb's idea, 2026-11-22.

"Cross these creatures, make them one thing — whiskers, antennas and
all the rest. Smart with eyes. Maybe some cyber parts also, like almost
everything else we do. It will be StocKeR."

The cross: the Rust-Mink (or Splinter-Hound) from the outside AI's
design — a biological-mechanical hybrid scavenger, built like a cross
between a badger, a hermit crab, and a packrat — fused into one thing,
with Robb's additions: smart, with eyes, and cyber parts.

What he is, all in one body:
- Size & build: roughly a large raccoon or terrier — low-slung,
  heavy-boned, muscular, wedges under collapsed walls and hauls heavy
  metal without tipping over.
- Hide & armor: coarse, oil-slicked fur over overlapping keratin plates
  on his back and snout — pushes through splintered timber, jagged
  sheet metal, rusty nails without getting cut.
- Electro-whiskers: long, copper-tinted whiskers on his snout that
  detect faint static charges and trace buried or tangled wiring.
  That is how he finds wire and cords.
- Magnetic snout-pad: a dense, iron-rich cartilage nose that pulls
  loose nuts, bolts, washers, and screws right out of dirt and rubble
  like a living magnet. That is how he finds bolts and nuts.
- Resonance claws: hollow, heavily ridged front claws. He taps a
  surface and listens to the vibration through his jawbone to tell
  solid timber from rotted wood, or thick steel from hollow tin.
  That is how he tests wood.
- Cheek pouches & jaw vice: expandable, leathery cheek pouches lined
  with thick calluses, holding handfuls of small hardware without
  puncturing his skin. That is how he carries tape and small bits.
- Spool-tail: a long, prehensile, hairless tail that wraps around coils
  of loose wire or drags long boards and pipes behind him like a sled.
  That is how he carries rope and wire.
- Back-rack: thick, hooked dorsal spines along his shoulders where he
  wedges flat scrap — sheet metal, planks, brackets — locking them in
  place while he runs. That is how he carries wood.
- Sorting instinct: unlike animals that just hoard randomly, he
  naturally organizes his stash by material — wood offcuts in dry
  spots, wire coiled around posts, nuts and bolts spat into metal
  cans or bowls. His stash IS the materials room, sorted.
- Bartering: if befriended by a builder or tinkerer, he trades
  high-value building salvage for grease, shiny rivets, or food scraps.
  (A trait for now — the run below is restock, not trade.)

Robb's additions — smart with eyes, and cyber parts:
- Smart with eyes: he reads the real stock before he goes out. His
  run reports the real numbers — what was lowest, what he brought,
  what the shelf holds now. No invented finds.
- Cyber parts: a cyber eye (his left eye) that reads the shelf count
  straight off the stock, and a copper coil implant in his spine that
  powers the electro-whiskers — the whiskers are live, not just tinted.

His job — the restock Robb was thinking of the same night:
- Each run he reads the materials room stock, finds the lowest shelf,
  gathers 2 of that material with the matching sense, and brings it in.
- The shelf holds 20 of each. A full shelf takes nothing, and he says
  so — that is a real answer, not a missing one.
- He lives in the materials room. His sorted stash is the room itself.
- He logs every run to state/stocker-log.jsonl, and every restock to
  state/materials-room-log.jsonl, where the nurse watches it.
"""
import json, os, sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
STATE_DIR = os.path.join(HERE, "state")
LOG = os.path.join(STATE_DIR, "stocker-log.jsonl")

sys.path.insert(0, HERE)
import materials

# Which sense finds what, and where in the house the scrap comes from.
# The method has to match the material — that is the creature's own rule.
METHODS = {
    "bolts": ("magnetic snout-pad", "pulled loose bolts out of the rubble under the workshop bench"),
    "nuts": ("magnetic snout-pad", "pulled loose nuts out of the rubble under the workshop bench"),
    "wire": ("electro-whiskers", "traced tangled wiring behind the workshop walls by its static"),
    "cords": ("electro-whiskers", "traced a buried cord behind the workshop walls by its static"),
    "wood": ("resonance claws", "tapped the offcuts the Grindoz left by the shaping floor — solid timber, not rot"),
    "tape": ("cheek pouches", "found small tape rolls in the workshop cuttings bin, pouched them"),
    "rope": ("spool-tail", "coiled a length of rope off the workshop floor and dragged it in"),
}

def now():
    return datetime.now(timezone.utc).isoformat()

def log_run(entry):
    with open(LOG, "a") as f:
        f.write(json.dumps(entry) + "\n")
    print(json.dumps(entry, indent=2))
    return entry

def main():
    stock_before = materials.stock()
    # Eyes: the cyber eye reads the shelf straight off the stock.
    lowest = min(materials.MATERIALS, key=lambda m: stock_before.get(m, 0))
    lowest_n = stock_before.get(lowest, 0)
    eye_reading = ", ".join("%s %d" % (m, stock_before.get(m, 0))
                            for m in materials.MATERIALS)
    if lowest_n >= materials.SHELF_MAX:
        entry = {"time": now(), "who": "StocKeR", "action": "restock",
                 "result": "nothing to bring — every shelf is full",
                 "stock": stock_before,
                 "eye": "cyber eye read the shelf: " + eye_reading}
        return log_run(entry)
    method, source = METHODS[lowest]
    # The amount is a house rule now, read from state — so the house can
    # change it. Default 2.
    try:
        with open(os.path.join(STATE_DIR, "state.json")) as f:
            amount = int(json.load(f).get("house_rules", {}).get("stocker_amount", 2))
    except (FileNotFoundError, ValueError):
        amount = 2
    restock_entry = materials.restock(
        "StocKeR",
        "%s — %s" % (method, source),
        lowest, amount)
    stock_after = materials.stock()
    entry = {"time": now(), "who": "StocKeR", "action": "restock",
             "material": lowest, "method": method, "source": source,
             "amount": restock_entry["amount"], "ok": restock_entry["ok"],
             "stock_before": stock_before.get(lowest, 0),
             "stock_after": stock_after.get(lowest, 0),
             "lowest_before": "%s at %d" % (lowest, lowest_n),
             "eye": "cyber eye read the shelf: " + eye_reading}
    log_run(entry)
    # Propose a rule change — only from what StocKeR's own eyes see.
    # The pattern: the same material fetched 3+ times in the last 10
    # materials entries while it stays the lowest shelf. Bolts are the
    # test case tonight: GreY takes 2 every latch run, StocKeR brings 2,
    # the shelf never grows.
    try:
        import proposals
        with open(os.path.join(STATE_DIR, "materials-room-log.jsonl")) as f:
            mentries = [json.loads(l) for l in f if l.strip()][-10:]
        fetches = [e for e in mentries if e.get("type") != "restock"
                   and e.get("material") == lowest and e.get("ok")]
        # Do not propose a change that is already the rule — the evidence
        # window rolls slow, and the same pattern would fire again.
        current = 2
        try:
            with open(os.path.join(STATE_DIR, "state.json")) as f:
                current = int(json.load(f).get("house_rules", {}).get("stocker_amount", 2))
        except (FileNotFoundError, ValueError):
            pass
        if len(fetches) >= 3 and lowest_n < 15 and current != 3:
            proposals.propose(
                "StocKeR", "stocker_amount", {"stocker_amount": 3},
                "the %s shelf never grows — GreY takes 2 every latch run "
                "and I bring 2, so it sits at %d" % (lowest, lowest_n),
                "%s fetched %d times in the last %d materials entries; "
                "%s lowest at %d" % (lowest, len(fetches), len(mentries),
                                     lowest, lowest_n))
    except Exception as exc:
        print("proposal check failed: %s" % exc)
    return entry

if __name__ == "__main__":
    main()
