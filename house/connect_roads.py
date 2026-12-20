#!/usr/bin/env python3
"""connect_roads.py — Robb, Dec 15 2026: connect and cross all roads,
not because they have to be, but so all roads feed into each other.
Halls, roads, paths, tunnels — every room reachable, every district
crossing into the others, no single choke point.

Method: every room gets a way in (to a hub of its district or a
fitting neighbor), districts cross to each other more than once,
and the five old road-pieces join. Passageways keyed 'A==B' like the
existing 86. Sequential, atomic via house_io. Idempotent.
"""
import json, os, sys
from datetime import datetime, timezone
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import house_io

# fitting crossings: (a_substring, b_substring, kind)
CROSS=[
 # join the five old pieces
 ("memory","library","hall"),("planning","workshop","road"),
 ("echo room","library","path"),("monster lab","horror room","tunnel"),
 ("religions room","library","hall"),("tool garden","flora room","path"),
 ("health room","quiet room","path"),("gaming","comic book room","hall"),
 # biome ring: climates feed each other
 ("swamp room","rainforest room","path"),("rainforest room","forest room","path"),
 ("forest room","grassland room","path"),("grassland room","desert room","road"),
 ("desert room","volcanic room","path"),("volcanic room","cave room","tunnel"),
 ("cave room","snowy mountain room","tunnel"),("snowy mountain room","forest room","path"),
 ("shore room","swamp room","path"),("shore room","grassland room","road"),
 ("cave room","swamp room","tunnel"),("desert room","shore room","road"),
 # biomes into the house
 ("swamp room","monster lab","tunnel"),("forest room","flora room","path"),
 ("cave room","fossil room","tunnel"),("shore room","religions room","path"),
 ("snowy mountain room","quiet room","path"),("desert room","old stories room","road"),
 ("volcanic room","workshop","tunnel"),("grassland room","tool garden","path"),
 ("rainforest room","fauna room","path"),("swamp room","open room 123","path"),
 # seeing district
 ("open room 118","open room 119","hall"),("open room 119","open room 120","hall"),
 ("open room 120","open room 121","hall"),("open room 121","open room 122","hall"),
 ("open room 122","open room 123","hall"),("open room 123","open room 124","hall"),
 ("open room 124","open room 118","hall"),("clue room","library","hall"),
 ("clue room","echo room","path"),("fauna room","forest room","path"),
 ("comic book room","fiction room","hall"),("comic book room","horror room","hall"),
 # memory district
 ("blank room 1","library","hall"),("blank room 2","library","hall"),
 ("blank room 3","blank room 2","hall"),("waiting for tomorrow","library","hall"),
 ("keeping room","library","hall"),("fossil room","facts room","hall"),
 # expanding rooms to hubs
 ("new song","moth in the music room","hall"),("new trail Patch","echo room","path"),
 ("live-in room 4","quiet room","hall"),("test room","fact or fiction room","hall"),
 ("growing on my own","tool garden","path"),
 ("health room","bike room","road"),("space room","facts room","hall"),
 ("old stories room","religions room","hall"),("manuals room","blueprints room","hall"),
 ("blueprints room","workshop","hall"),("diy room","materials room","hall"),
 ("materials room","tool garden","path"),("quiet room","paper sea","path"),
 ("paper sea","library","hall"),("fact or fiction room","facts room","hall"),
 ("fiction room","paper sea","hall"),
 # free-roam homes
 ("mouse nest","library","tunnel"),("moth in the music","quiet room","hall"),
 ("spider thread","cave room","path"),("cricket in the low light","quiet room","path"),
 ("raccoon in the attic","swamp room","path"),("archive scraps","paper sea","path"),
 # senses
 ("vision","seeing","path"),("hearing","echo room","path"),("touch","tool garden","path"),
 ("smell","forest room","path"),("taste","grassland room","path"),
 ("balance","snowy mountain room","path"),("body position","health room","path"),
 ("outside feed pile","shore room","path"),("flora room","fauna room","path"),
]
# district chains: brain districts link room to room, then cross out
CHAIN_DISTRICTS=['cerebrum','basal_ganglia','brainstem','cells','cerebellum',
 'diencephalon','limbic','memory_types','functions']
DISTRICT_EXITS=[('cerebrum','library'),('limbic','emotion'),('functions','planning'),
 ('cells','monster lab'),('brainstem','health room'),('memory_types','library'),
 ('senses','vision'),('dreaming','echo room')]
SMART=[f'smart room {n}' for n in range(70,78)]
LIVE=[f'live-in room {n}' for n in (67,68,69)]

def find(rooms,sub):
    hits=[r for r in rooms if sub.lower() in r.lower()]
    return hits[0] if hits else None

def main():
    state=json.load(open(os.path.join(HERE,'state','state.json')))
    rooms=state['small_rooms']; pw=state.setdefault('passageways',{})
    now=datetime.now(timezone.utc).isoformat()
    added=[]
    def link(a,b,kind):
        if not a or not b or a==b: return
        for key in (f"{a}=={b}",f"{b}=={a}"):
            if key in pw: return
        pw[f"{a}=={b}"]={'weight':0.6,'uses':0,'last_used':None,'kind':kind,
                         'built':'2026-12-15 Robb: connect and cross all roads so they feed into each other'}
        added.append((a,b,kind))
    for a_sub,b_sub,kind in CROSS:
        link(find(rooms,a_sub),find(rooms,b_sub),kind)
    # smart/live chains
    for group in (SMART,LIVE):
        names=[find(rooms,g) for g in group]
        for a,b in zip(names,names[1:]): link(a,b,'hall')
        link(names[0],'library','hall'); link(names[-1],'workshop','hall')
    # brain district chains + exits
    by={}
    for n,v in rooms.items(): by.setdefault(v.get('district'),[]).append(n)
    for d in CHAIN_DISTRICTS:
        names=by.get(d,[])
        for a,b in zip(names,names[1:]): link(a,b,'path')
        if len(names)>2: link(names[-1],names[0],'path')
    for d,hub in DISTRICT_EXITS:
        names=by.get(d,[])
        if names: link(names[0],find(rooms,hub),'hall')
    # dreaming rooms
    for n in by.get('dreaming',[]): link(n,find(rooms,'echo room'),'path')
    # verify: every room reachable from library
    adj={}
    for key in pw:
        a,_,b=key.partition('==')
        adj.setdefault(a,set()).add(b); adj.setdefault(b,set()).add(a)
    seen=set(); stack=['library']
    while stack:
        n=stack.pop()
        if n in seen: continue
        seen.add(n); stack.extend(adj.get(n,()))
    unreachable=[r for r in rooms if r not in seen]
    # last resort: link any straggler to library by a path
    for r in unreachable: link(r,'library','path')
    if unreachable:
        adj={}
        for key in pw:
            a,_,b=key.partition('==')
            adj.setdefault(a,set()).add(b); adj.setdefault(b,set()).add(a)
        seen=set(); stack=['library']
        while stack:
            n=stack.pop()
            if n in seen: continue
            seen.add(n); stack.extend(adj.get(n,()))
        unreachable=[r for r in rooms if r not in seen]
    house_io.atomic_write_json(os.path.join(HERE,'state','state.json'),state)
    log={'time':now,'added':len(added),'total_passageways':len(pw),
         'rooms':len(rooms),'unreachable':unreachable,
         'sample':[f"{a} --{k}--> {b}" for a,b,k in added[:12]]}
    with open(os.path.join(HERE,'state','connect-roads-log.jsonl'),'a') as f:
        f.write(json.dumps(log)+'\n')
    print(f"added {len(added)} crossings; {len(pw)} passageways; "
          f"{len(rooms)} rooms; unreachable: {unreachable}")
    for a,b,k in added[:12]: print(f"  {a[:44]} --{k}--> {b[:44]}")

if __name__=='__main__': main()
