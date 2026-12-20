#!/usr/bin/env python3
"""war_supplies.py — Robb, Dec 15 2026: ammo and war supplies don't
fall out of thin air. Tribes must make them, steal them, trade for
them. Firecracker ordnance is finite: every broadside spends stock,
every raid can take stock, workshops and forges make stock slowly.
No stock, no battle — a crew with empty magazines must raid, trade,
or make before it can fight again.
Own state/log. Reads state.json never writes it. Sequential tick.
"""
import json, os, random, sys
from datetime import datetime, timezone
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import house_io
STATE=os.path.join(HERE,'state','war-supplies-state.json')
LOG=os.path.join(HERE,'state','war-supplies-log.jsonl')
SUPPLIES=['firecracker shells','smoke arrows','grapple lines','repair timber',
 'sail cloth','lantern oil','rat feed','bug harness leather']
# who makes what, true to form
MAKES={'Bannerhold Clan':['repair timber','grapple lines'],
 'Longship Kin':['sail cloth','grapple lines'],
 'Black Banner Free Company':['smoke arrows'],
 'Convoy Wardens':['rat feed','lantern oil'],
 'Engineer Corps':['firecracker shells','repair timber'],
 'Night Raiders':['smoke arrows','bug harness leather'],
 'Sky Lantern Wing':['lantern oil','bug harness leather'],
 'Deepwater Clan':['firecracker shells','sail cloth']}
STEALS={'Black Banner Free Company':True,'Night Raiders':True,'Longship Kin':True}

def main():
    st={'stock':{},'runs':0}
    if os.path.exists(STATE): st=json.load(open(STATE))
    for tribe in MAKES:
        st['stock'].setdefault(tribe,{s:5 for s in SUPPLIES})
    rng=random.Random(); st['runs']+=1; events=[]
    for tribe,stock in st['stock'].items():
        # making: slow, real work
        for s in MAKES[tribe]:
            if rng.random()<0.7:
                stock[s]+=rng.randint(1,3)
        # stealing: raider tribes take from a random other tribe
        if tribe in STEALS and rng.random()<0.5:
            victim=rng.choice([t for t in st['stock'] if t!=tribe])
            s=rng.choice(SUPPLIES)
            take=min(stock[s] and rng.randint(1,4), st['stock'][victim][s])
            if take>0:
                st['stock'][victim][s]-=take; stock[s]+=take
                events.append(f"{tribe} stole {take} {s} from {victim}")
        # spending: patrols and drills use stock
        for s in ('lantern oil','rat feed'):
            if stock[s]>0 and rng.random()<0.6: stock[s]-=1
    # trading: a tribe low on one supply swaps surplus for it with a
    # tribe that has plenty and wants what the first can spare.
    # Two for two, one trade per tribe per run — no thin air either way.
    traded=set()
    for tribe,stock in st['stock'].items():
        if tribe in traded: continue
        needs=[s for s in SUPPLIES if stock[s]<3]
        rng.shuffle(needs)
        for need in needs:
            spares=[s for s in SUPPLIES if s!=need and stock[s]>=7]
            if not spares: break
            partners=[t for t in st['stock'] if t!=tribe and t not in traded
                      and st['stock'][t][need]>=7
                      and any(st['stock'][t][s]<5 for s in spares)]
            if not partners: continue
            partner=rng.choice(partners)
            give=rng.choice([s for s in spares if st['stock'][partner][s]<5])
            stock[need]+=2; st['stock'][partner][need]-=2
            stock[give]-=2; st['stock'][partner][give]+=2
            traded.add(tribe); traded.add(partner)
            events.append(f"{tribe} traded 2 {give} to {partner} for 2 {need}")
            break
    # battle cost: only a real flagship battle in the newest doctrine
    # record spends shells, and each battle is charged once — a called-off
    # raid or a quiet tick costs no ammo.
    doc_path=os.path.join(HERE,'state','war-doctrine-state.json')
    doc_log=os.path.join(HERE,'state','war-doctrine-log.jsonl')
    battle=False
    if os.path.exists(doc_log):
        lines=[ln for ln in open(doc_log) if ln.strip()]
        if lines:
            rec=json.loads(lines[-1])
            if rec.get('time')!=st.get('last_battle_charged') and any(
                e.get('event') in ('flagship taken','flagship retaken','raid repelled')
                for e in rec.get('events',[])):
                battle=True; st['last_battle_charged']=rec.get('time')
    if battle and os.path.exists(doc_path):
        doc=json.load(open(doc_path))
        holder=doc.get('claims',{}).get('flagship — biggest hull, banner mast')
        if holder:
            side={'Grindoz':['Bannerhold Clan','Convoy Wardens','Engineer Corps','Sky Lantern Wing'],
                  'Demoz':['Longship Kin','Black Banner Free Company','Night Raiders','Deepwater Clan']}
            for crew,tribes in side.items():
                shells=sum(st['stock'][t]['firecracker shells'] for t in tribes)
                if shells>=3:
                    left=3
                    for t in tribes:
                        take=min(left,st['stock'][t]['firecracker shells'])
                        st['stock'][t]['firecracker shells']-=take; left-=take
                    events.append(f"{crew} spent 3 firecracker shells in the flagship fighting ({shells-3} left)")
                else:
                    events.append(f"{crew} is LOW on shells ({shells}) — must make, steal, or trade before a real broadside")
    house_io.atomic_write_json(STATE,st)
    house_io.append_jsonl(LOG,{'time':datetime.now(timezone.utc).isoformat(),
      'run':st['runs'],'events':events,'stock':st['stock']})
    for e in events: print(e)
    for tribe,stock in st['stock'].items():
        print(tribe,'shells',stock['firecracker shells'],'total',sum(stock.values()))

if __name__=='__main__': main()
