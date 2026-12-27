#!/usr/bin/env python3
"""ship_economy.py — Robb, Dec 20 2026 evening: "The buying of
swords and pistols building up the ship on there ideas also" and
"Wreckage parts an drift used to build plunder all that stuff from
game"

Black Flag economy for the crews: general stores selling swords and
pistols for reales (pieces of eight), ships built up tier by tier —
hull, cannons, mortar, ram, sails, crew quarters, the Jackdaw
upgrade path, marked game — and a salvage economy under it all:
wreckage parts and driftwood gathered off banks and wrecks, plunder
from prizes (rum, sugar, cloth, metal, wood), used to build, repair
and upgrade. Earned, not free, same law as everything else: prizes
taken by fear or boarding, cargo traded, salvage gathered — purse
and hold fill from work, empty from buying. No reales, no cutlass.
One round a day on Robb's date; second run gates. Sequential tick.
Own state/log; paints store/shipyard setting into chart rooms.
"""
import json, os, random, sys
from datetime import datetime, timezone
try:
    from zoneinfo import ZoneInfo
    TZ=ZoneInfo('America/New_York')
except Exception:
    TZ=timezone.utc
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import house_io
STATE=os.path.join(HERE,'state','state.json')
OWN=os.path.join(HERE,'state','ship-economy-state.json')
LOG=os.path.join(HERE,'state','ship-economy-log.jsonl')

# General store: swords and pistols, prices in reales (pieces of
# eight). Tiers like the game; a captain's blade costs a prize.
STORE={
 'common cutlass':{'price':40,'kind':'sword'},
 'officer cutlass':{'price':120,'kind':'sword'},
 'captain cutlass, brass guard':{'price':300,'kind':'sword'},
 'common pistol':{'price':60,'kind':'pistol'},
 'officer pistol, rifled':{'price':180,'kind':'pistol'},
 'captain pistol pair':{'price':450,'kind':'pistol'},
 'powder and shot, keg':{'price':25,'kind':'supply'},
 'medicine chest':{'price':90,'kind':'supply'},
}
# Jackdaw upgrade path, marked game: each tier costs reales plus
# salvage materials. Levels 1-3, dearer every tier.
UPGRADES={
 'hull':{'note':'thicker planking, scars shrugged off'},
 'cannons':{'note':'more guns a side, broadside weight'},
 'mortar':{'note':'long arc fire over banks and walls'},
 'ram':{'note':'iron-shod bow for boarding speed'},
 'sails':{'note':'more canvas, weather gauge won'},
 'crew quarters':{'note':'more hammocks, bigger boarding party'},
}
def upgrade_cost(part,level):  # level being bought, 1..3
    base={'hull':(150,'wood'),'cannons':(200,'metal'),
          'mortar':(250,'metal'),'ram':(120,'metal'),
          'sails':(100,'cloth'),'crew quarters':(80,'wood')}[part]
    return {'reales':base[0]*level, base[1]:2*level}
# Plunder and salvage: what prizes and wrecks actually give.
PLUNDER=['rum','sugar','cloth','metal','wood']
SALVAGE=['wreckage parts','driftwood','metal','cloth','wood']
SELL={'rum':8,'sugar':6,'cloth':5,'metal':7,'wood':4,
      'wreckage parts':9,'driftwood':3}
CREWS=['Grindoz','Demoz']
SHIPS={'Grindoz':'Grindoz brig','Demoz':'Demoz brig'}

ROOM_ECONOMY={
 108:'the chart room keeps the money chart too: general stores '
   'marked at Nassau, Havana, Kingston — swords and pistols '
   'priced in reales, pieces of eight — shipyards marked for '
   'hull, cannon, mortar, ram, sail and quarters work, the '
   'Jackdaw upgrade path inked hollow because it is game. '
   'Wreck crosses double as salvage grounds: wreckage parts and '
   'driftwood gathered there build the ships up.',
 116:'the cove is the shipyard: hulls careened on the sand, '
   'driftwood stacked by size, wreckage parts sorted — knees, '
   'planks, iron fittings — plunder casks of rum and sugar '
   'waiting on a buyer. Building up a ship happens here, timber '
   'by timber, nothing from thin air.',
 133:'Nassau shore general store: cutlasses and pistols on the '
   'wall, powder kegs under the counter, prices in reales and '
   'no credit for pirates. Driftwood and wreckage wash the bank '
   'after every blow; crews gather it at low tide and sell or '
   'build with it.',
}

def paint_rooms():
    st=json.load(open(STATE))
    rooms=list(st['small_rooms'].items())
    for num,text in ROOM_ECONOMY.items():
        name,room=rooms[num-1]
        room['black_flag_economy']={
            'added':'2026-12-20','from':'Robb',
            'words':'The buying of swords and pistols building up '
                    'the ship on there ideas also / Wreckage parts '
                    'an drift used to build plunder all that stuff '
                    'from game',
            'setting':text}
    house_io.atomic_write_json(STATE,st)

def main():
    paint_rooms()
    today=datetime.now(TZ).strftime('%Y-%m-%d')
    st={'purse':{c:0 for c in CREWS},'hold':{c:{} for c in CREWS},
        'arms':{c:[] for c in CREWS},
        'ship':{c:{p:0 for p in UPGRADES} for c in CREWS},
        'last_round':None,'rounds':0}
    if os.path.exists(OWN):
        old=json.load(open(OWN)); st.update(old)
    if st.get('last_round')==today:
        print('ship-economy already ran today',today); return
    rng=random.Random(); events=[]
    for crew in CREWS:
        # earning: prize by fear, prize by boarding, cargo run, or
        # a salvage day on the banks. All work, no thin air.
        roll=rng.random()
        if roll<0.35:
            gain=rng.randint(60,160)
            goods=rng.sample(PLUNDER,2)
            for g in goods:
                n=rng.randint(1,3)
                st['hold'][crew][g]=st['hold'][crew].get(g,0)+n
            st['purse'][crew]+=gain
            events.append(f"{crew} took a prize by fear — surrendered "
                          f"without a shot, {gain} reales and plunder "
                          f"({', '.join(goods)}) in the hold")
        elif roll<0.55:
            gain=rng.randint(40,120)
            g=rng.choice(PLUNDER); n=rng.randint(1,2)
            st['hold'][crew][g]=st['hold'][crew].get(g,0)+n
            st['purse'][crew]+=gain
            events.append(f"{crew} boarded a prize — scars both sides, "
                          f"{gain} reales and {n} {g} plundered")
        elif roll<0.8:
            got=[]
            for s in rng.sample(SALVAGE,2):
                n=rng.randint(1,3)
                st['hold'][crew][s]=st['hold'][crew].get(s,0)+n
                got.append(f"{n} {s}")
            events.append(f"{crew} worked the wreck banks — gathered "
                          +', '.join(got))
        else:
            gain=rng.randint(30,80); st['purse'][crew]+=gain
            events.append(f"{crew} ran cargo between ports — "
                          f"{gain} reales earned")
        # selling surplus plunder/salvage at the general store,
        # keeping building stock back for upgrades.
        for good,price in SELL.items():
            have=st['hold'][crew].get(good,0)
            keep=4 if good in ('wood','metal','cloth') else 0
            sell=max(0,have-keep)
            if sell and rng.random()<0.7:
                st['hold'][crew][good]-=sell
                st['purse'][crew]+=sell*price
                events.append(f"{crew} sold {sell} {good} at the "
                              f"general store for {sell*price} reales")
        # spending: one buy a day — ship upgrade first if materials
        # and purse allow, else arms from the store wall.
        bought=False
        parts=[p for p in UPGRADES if st['ship'][crew][p]<3]
        rng.shuffle(parts)
        for part in parts:
            lvl=st['ship'][crew][part]+1
            cost=upgrade_cost(part,lvl)
            mat=[m for m in cost if m!='reales'][0]
            if (st['purse'][crew]>=cost['reales']
                    and st['hold'][crew].get(mat,0)>=cost[mat]):
                st['purse'][crew]-=cost['reales']
                st['hold'][crew][mat]-=cost[mat]
                st['ship'][crew][part]=lvl
                events.append(f"{crew} built up the {SHIPS[crew]}: "
                              f"{part} tier {lvl} ({UPGRADES[part]['note']}) "
                              f"for {cost['reales']} reales and "
                              f"{cost[mat]} {mat}")
                bought=True; break
        if not bought:
            afford=[i for i,info in STORE.items()
                    if st['purse'][crew]>=info['price']
                    and i not in st['arms'][crew]]
            if afford and rng.random()<0.8:
                item=rng.choice(afford)
                st['purse'][crew]-=STORE[item]['price']
                st['arms'][crew].append(item)
                events.append(f"{crew} bought {item} at the general "
                              f"store for {STORE[item]['price']} reales")
            else:
                events.append(f"{crew} bought nothing — purse "
                              f"{st['purse'][crew]} reales, saving "
                              "for ship work")
    st['last_round']=today; st['rounds']=st.get('rounds',0)+1
    st['store']=STORE; st['upgrades']=UPGRADES
    house_io.atomic_write_json(OWN,st)
    house_io.append_jsonl(LOG,{'time':datetime.now(timezone.utc).isoformat(),
        'date':today,'round':st['rounds'],'events':events,
        'purse':st['purse'],'ship':st['ship']})
    for e in events: print(e)

if __name__=='__main__': main()
