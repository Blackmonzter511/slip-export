#!/usr/bin/env python3
"""Smart walls — Robb's idea 2026-11-04, reminded 2026-12-13: "the walls
having changing pictures etc. like we made them. Rooms change to moods."
Pictures on house walls change with mood: night/day outside, moon phase,
and what the house has been doing. Each room with pictures gets a
featured picture that rotates; night favors moon/dark pictures, day
favors bright ones. Writes only its own state/log."""
import json, os, sys, hashlib
from datetime import datetime
from zoneinfo import ZoneInfo
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import house_io
STATE=os.path.join(HERE,"state","smart-walls-state.json")
LOG=os.path.join(HERE,"state","smart-walls-log.jsonl")
PASSERS=("patch","grindoz","demoz","crash","ember","phase","grazer","raven",
         "wyrm","dragon","mouse","moth","spider","cricket","rocky","scrapz",
         "bookworm","fenrir","odin")
def recent_passers():
    """Read who has been moving through the house lately, from the tails
    of the house's own logs — the walls answering who passed, Robb
    2026-12-13: 'like a smart house that read you as you pass through.'"""
    found=[]
    state_dir=os.path.join(HERE,"state")
    try: names=sorted(os.listdir(state_dir))
    except Exception: names=[]
    for name in names:
        if not name.endswith((".jsonl",".log")) or name.startswith("smart-walls"): continue
        try:
            with open(os.path.join(state_dir,name),"rb") as f:
                f.seek(0,2); size=f.tell(); f.seek(max(0,size-20000))
                tail=f.read().decode("utf-8","ignore").lower()
        except Exception: continue
        for who in PASSERS:
            if who in tail and who not in found: found.append(who)
    return found
def run():
    now=datetime.now(ZoneInfo("America/New_York"))
    outside={}
    try: outside=json.load(open(os.path.join(HERE,"state","outside-state.json")))
    except Exception: pass
    mood=outside.get("outside","night")
    passers=recent_passers()
    s=json.load(open(os.path.join(HERE,"state","state.json")))
    featured={}
    for room,rec in s.get("small_rooms",{}).items():
        pics=(rec.get("pictures_on_wall") or {}).get("pictures") or []
        if not pics: continue
        # mood-weighted pick, stable within the hour, changes as mood/time change
        def score(p):
            w=p["what"].lower(); sc=0
            if mood in ("night","dusk") and any(k in w for k in ("moon","night","dark","raven","orb","valhalla","fenrir","wild hunt")): sc+=3
            if mood in ("day","dawn") and any(k in w for k in ("tree","yggdrasil","symbols","meadow","arch","grazer")): sc+=3
            # the wall reads who passed: a picture naming a recent passer
            # rises to meet them
            sc+=4*sum(1 for who in passers if who in w)
            sc+=int(hashlib.md5((room+p["what"]+now.strftime("%Y-%m-%d-%H")).encode()).hexdigest()[:4],16)%5
            return sc
        best=max(pics,key=score)
        met=[who for who in passers if who in best["what"].lower()]
        featured[room]={"featured":best["what"],"mood":mood,
                        "read_who_passed":met}
    entry={"time":now.isoformat(),"mood":mood,"light":outside.get("light"),
           "recent_passers_read":passers,"featured":featured}
    house_io.atomic_write_json(STATE,entry)
    with open(LOG,"a") as f: f.write(json.dumps(entry)+"\n")
    print(json.dumps({"mood":mood,"rooms_changed":len(featured),
          "featured":{r:v["featured"] for r,v in featured.items()}}))
    return entry
if __name__=="__main__": run()
