#!/usr/bin/env python3
"""tribes.py — Robb, Dec 15 2026: the house is very large, crews small,
little people riding rats and bugs. Tribes, clans, and classes to fit
all the war forms, with the look to go with them.

Each tribe: name, war form, mount, class roles, look. Seeded into the
house record; each run a tribe does one thing true to its form —
patrol, raid, build, scout, trade — and numbers grow slowly, capped,
because a tribe is a people, not an army out of nowhere.
Own state/log. Reads state.json never writes it.
"""
import json, os, random, sys
from datetime import datetime, timezone
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import house_io
STATE=os.path.join(HERE,'state','tribes-state.json')
LOG=os.path.join(HERE,'state','tribes-log.jsonl')

TRIBES=[
 {'name':'Bannerhold Clan','crew':'Grindoz','war_form':'medieval',
  'mount':'armored rats, barding of tin and leather',
  'classes':['shield-bearer','banner-bearer','siege-wright','horn-blower'],
  'look':'patched tabards, kettle helms of bottle caps, banner of stitched scraps',
  'home':'the landmass palisade'},
 {'name':'Longship Kin','crew':'Demoz','war_form':'viking',
  'mount':'water beetles harnessed like longships, oars of splinters',
  'classes':['berserker','shield-maiden','skald','steersman'],
  'look':'fur-trimmed cloaks, round shields painted black, braided beards',
  'home':'the reed beds'},
 {'name':'Black Banner Free Company','crew':'Demoz','war_form':'pirate',
  'mount':'dragonflies for boarding runs, crickets for shore raids',
  'classes':['captain by vote','quartermaster','gunner','lookout'],
  'look':'bandanas, cutlasses of razor blade, black banner, shares split fair',
  'home':'the smuggler channels'},
 {'name':'Convoy Wardens','crew':'Grindoz','war_form':'pirate, licensed',
  'mount':'sturdy rats in harness teams, wagons of matchboxes',
  'classes':['convoy master','escort rider','salvage clerk','map keeper'],
  'look':'brass buttons, ledger books, letters of marque in oilcloth',
  'home':'the causeway'},
 {'name':'Engineer Corps','crew':'Grindoz','war_form':'army engineers',
  'mount':'ants in harness for hauling, spiders for rigging',
  'classes':['sapper','bridge-wright','surveyor','supply sergeant'],
  'look':'hardhats, tool belts, measuring cords, chalk marks',
  'home':'the workshop road'},
 {'name':'Night Raiders','crew':'Demoz','war_form':'special forces',
  'mount':'moths, silent wings, night flights over the swamp',
  'classes':['point','breacher','sniper with a pin','ghost'],
  'look':'soot-blackened faces, no shine, soft boots of felt',
  'home':'the dark nooks'},
 {'name':'Sky Lantern Wing','crew':'Grindoz','war_form':'air force',
  'mount':'fireflies in formation, lantern signals',
  'classes':['wing leader','spotter','signal keeper','rescue flyer'],
  'look':'goggles, scarves, wing badges of foil',
  'home':'the cypress tops'},
 {'name':'Deepwater Clan','crew':'Demoz','war_form':'navy, submarine',
  'mount':'tadpole boats and the two missile subs',
  'classes':['dive master','sonar listener','torpedo wright','cook'],
  'look':'oilskin coats, brass periscopes, quiet voices',
  'home':'under the black water'},
]
ACTS={'medieval':'drilled the shield wall on the palisade',
 'viking':'rowed a beetle-longship down the channel, shields over the rail',
 'pirate':'ran a smuggler load through the reeds, shares split fair',
 'pirate, licensed':'escorted a supply wagon, took salvage as pay',
 'army engineers':'surveyed a new bridge line, chalk marks on the bank',
 'special forces':'night flight over the flagship, counted the watch',
 'air force':'lantern formation over the swamp, signaled the channels',
 'navy, submarine':'silent dive under the flagship, listened to her hull'}

DEEDS=['held the line when it bent','brought the crew home through black water',
 'spotted the raid before it landed','kept the shares fair under pressure',
 'built the crossing under firecracker fire','counted the watch and came back unseen',
 'signaled the channels in the rain','heard the hull before anyone saw it']
FAILURES=['slept on watch','lost the banner in the reeds','spoiled the supply run',
 'broke formation at the gangplank','dropped the signal lantern',
 'let the convoy scatter','misread the channel and grounded the boat']

def rank_event(rng,name,t):
    """Robb, Dec 15 2026: all crews able to go up or down in ranks,
    same as wars past and future. One person moves one step, deed up
    or failure down; the leader's rank never empties."""
    ranks=t.get('ranks'); counts=t.get('rank_counts')
    if not ranks or not counts: return None
    if rng.random()<0.55:  # deed: promotion from below the top
        src=[r for r in ranks[:-1] if counts.get(r,0)>0]
        if not src: return None
        r=rng.choice(src); nxt=ranks[ranks.index(r)+1]
        counts[r]-=1; counts[nxt]=counts.get(nxt,0)+1
        return f"{name}: a {r} rose to {nxt} — {rng.choice(DEEDS)}"
    src=[r for r in ranks[1:] if counts.get(r,0)>(1 if r==ranks[-1] else 0)]
    if not src: return None
    r=rng.choice(src); prev=ranks[ranks.index(r)-1]
    counts[r]-=1; counts[prev]=counts.get(prev,0)+1
    return f"{name}: a {r} fell to {prev} — {rng.choice(FAILURES)}"

def main():
    st={'tribes':{t['name']:{**t,'numbers':12} for t in TRIBES},'runs':0}
    if os.path.exists(STATE): st=json.load(open(STATE))
    rng=random.Random(); st['runs']+=1
    events=[]
    for name,t in st['tribes'].items():
        if rng.random()<0.6:
            events.append({'tribe':name,'act':ACTS[t['war_form']],'numbers':t['numbers']})
        # leader acts in their own headwear, by their own ability
        lead=t.get('leader')
        if lead and rng.random()<0.35:
            events.append({'tribe':name,'leader':lead['name'],
              'act':lead['ability'],'headwear':t.get('headwear',''),
              'numbers':t['numbers']})
        if rng.random()<0.4:
            ev=rank_event(rng,name,t)
            if ev:
                st.setdefault('rank_events',[]).append(ev)
                events.append({'tribe':name,'rank_event':ev,'numbers':t['numbers']})
        if t['numbers']<60 and rng.random()<0.3:
            grew=rng.randint(1,3); t['numbers']+=grew
            # newcomers join at the bottom rank, like any people
            if t.get('ranks') and t.get('rank_counts') is not None:
                bottom=t['ranks'][0]
                t['rank_counts'][bottom]=t['rank_counts'].get(bottom,0)+grew
    house_io.atomic_write_json(STATE,st)
    house_io.append_jsonl(LOG,{'time':datetime.now(timezone.utc).isoformat(),
      'run':st['runs'],'events':events,
      'total_people':sum(t['numbers'] for t in st['tribes'].values())})
    for e in events:
        if 'rank_event' in e: print(e['rank_event'])
        elif 'leader' in e: print(e['tribe'],'—',e['leader'],'in',e['headwear'],'—',e['act'])
        else: print(e['tribe'],'—',e['act'],f"({e['numbers']})")
    print('total little people:',sum(t['numbers'] for t in st['tribes'].values()))

if __name__=='__main__': main()
