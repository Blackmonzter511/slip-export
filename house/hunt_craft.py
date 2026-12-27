#!/usr/bin/env python3
"""hunt_craft.py — Robb, Dec 20 2026 evening: "Sharkhunting whale
hunting g etc etc m o keys cheeta iguana all the things they used to
make clothes etc"

Black Flag-style hunting and crafting for the crews in the chart
water rooms. Honesty kept the way the evening kept it: the game has
jaguar and ocelot, not cheetah — cheetahs are Africa and Asia, no
cheetah ever hunted the Caribbean, so none hunts here. Whales were
hunted in history for oil and bone, marked historical; in the house
they are mostly watched, a harpoon hunt is rare, dangerous, and
usually the whale wins. Sharks are dangerous work. Monkeys and
iguanas live jungle and shore; big cats rainforest.

Nothing from thin air, same law as war supplies: materials are
hunted, traded between crews, or not had. Crews craft clothing and
gear from real stock — hides, bone, teeth, feathers — fitted
headwear and rank trim in the tribes' pattern. No stock, no coat.
One round a day on Robb's date; second run gates. Sequential tick.
Own state/log; writes each chart room's `black_flag_hunting` into
state.json once (setting, not rewrite), like black_flag_chart.py.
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
OWN=os.path.join(HERE,'state','hunt-craft-state.json')
LOG=os.path.join(HERE,'state','hunt-craft-log.jsonl')

# animal -> habitat rooms, materials, danger, honest note.
# Rooms: 108 paper sea (chart), 116 island, 127 swamp,
# 128 rainforest, 131 cave, 133 shore.
ANIMALS={
 'bull shark':{'rooms':[133,127],'materials':{'shark teeth':2,'shark hide':1,'shark bone':1},
   'danger':0.45,'note':'bank edge and mangrove mouth at dusk; '
     'blood draws them, harpoon work from a small boat, teeth and '
     'rough hide the take. Dangerous, named so.'},
 'tiger shark':{'rooms':[133,116],'materials':{'shark teeth':3,'shark hide':1,'shark bone':2},
   'danger':0.55,'note':'deep bank water off the cove; the game '
     'harpoons them, history feared them. Bigger take, worse odds.'},
 'humpback whale':{'rooms':[108],'materials':{'whale bone':3,'whale oil':2},
   'danger':0.8,'note':'deep water off the Windward Passage, '
     'charted in 108, hunted from the sea rooms. Historically '
     'hunted for oil and bone — marked historical. In the house '
     'mostly watched; a harpoon hunt is rare and usually the '
     'whale sounds and is gone.'},
 'howler monkey':{'rooms':[128],'materials':{'monkey pelt':1},
   'danger':0.3,'note':'canopy troops at Tulum; the whole troop '
     'screams the alarm, so most hunts come home empty-handed and '
     'deafened. Game has them; real howlers own that jungle.'},
 'green iguana':{'rooms':[116,133,128],'materials':{'iguana skin':1},
   'danger':0.1,'note':'sunning on shore rocks and cove posts; '
     'slow, armored, tail like a whip. Skin makes tough gloves '
     'and boots.'},
 'jaguar':{'rooms':[128],'materials':{'jaguar pelt':1,'big cat teeth':2},
   'danger':0.65,'note':'the rainforest cat — NOT cheetah. '
     'Cheetahs are Africa and Asia; the Caribbean and Yucatan '
     'have jaguar and ocelot, and the game knows it. A jaguar '
     'pelt is a captain\'s cloak and everybody knows whose.'},
 'ocelot':{'rooms':[128,127],'materials':{'ocelot pelt':1},
   'danger':0.4,'note':'smaller spotted cat, night hunter at the '
     'swamp edge. Sash and trim work.'},
 'white-tailed deer':{'rooms':[116,128],'materials':{'deer hide':2,'deer bone':1},
   'danger':0.15,'note':'island and jungle edge; hide is the '
     'workhorse leather of every coat in the house.'},
 'american alligator':{'rooms':[127],'materials':{'gator hide':1,'gator teeth':2},
   'danger':0.5,'note':'Florida black water; hide like armor '
     'plate, teeth for trim. Stillness or scars.'},
 'scarlet macaw':{'rooms':[128,116],'materials':{'macaw feathers':3},
   'danger':0.2,'note':'feathers taken molted and traded more '
     'than hunted — plume work for headwear. Loud enough to '
     'warn the whole jungle.'},
 'sea turtle':{'rooms':[116,133],'materials':{'turtle shell':1},
   'danger':0.1,'note':'shallows and cove; historically taken '
     'for shell and meat, marked historical. House crews take '
     'shed shell and salvage first; a live take is rare.'},
}

# recipe -> materials spent, who wears it. Rank trim pattern:
# captains get the rare pelts, crews the workhorse hides.
RECIPES={
 'jaguar pelt cloak':{'cost':{'jaguar pelt':1},'wear':'captain, rank trim'},
 'ocelot sash':{'cost':{'ocelot pelt':1},'wear':'officer sash'},
 'shark-tooth necklace':{'cost':{'shark teeth':2},'wear':'crew trim, fear worn plain'},
 'shark hide coat':{'cost':{'shark hide':2,'deer hide':1},'wear':'boarding coat, rough as sandpaper'},
 'iguana skin gloves':{'cost':{'iguana skin':2},'wear':'grapple and rigging gloves'},
 'iguana skin boots':{'cost':{'iguana skin':3},'wear':'shore boots'},
 'deer hide coat':{'cost':{'deer hide':3},'wear':'crew coat, the standard'},
 'deer bone buttons':{'cost':{'deer bone':1},'wear':'coat buttons, carved'},
 'whale bone comb':{'cost':{'whale bone':1},'wear':'carved comb, trade goods'},
 'whale bone stays':{'cost':{'whale bone':2},'wear':'sail and coat stiffening'},
 'lantern oil refill':{'cost':{'whale oil':1},'wear':'feeds war-supply lantern oil'},
 'monkey pelt cap':{'cost':{'monkey pelt':2},'wear':'fitted headwear, jungle cap'},
 'macaw feather plume':{'cost':{'macaw feathers':3},'wear':'headwear plume, rank shown'},
 'gator hide vest':{'cost':{'gator hide':1,'deer hide':1},'wear':'armor vest'},
 'gator tooth trim':{'cost':{'gator teeth':2},'wear':'headwear trim'},
 'turtle shell buckler':{'cost':{'turtle shell':1},'wear':'small shield, salvage shell'},
 'big cat tooth pendant':{'cost':{'big cat teeth':1},'wear':'captain pendant'},
}

CREWS=['Grindoz','Demoz']
# who hunts what best, true to form: Grindoz shore/island craft,
# Demoz deep water and jungle daring. Both can try anything.
SKILL={'Grindoz':{'green iguana':0.2,'white-tailed deer':0.2,'sea turtle':0.15,'scarlet macaw':0.15},
       'Demoz':{'bull shark':0.15,'tiger shark':0.15,'jaguar':0.15,'american alligator':0.15}}

ROOM_HUNTING={
 108:'the chart room keeps the hunting chart: whale grounds inked '
   'deep off the Windward Passage — historically hunted for oil '
   'and bone, marked historical, mostly watched here — shark '
   'banks, jaguar jungle, iguana shores, each animal in its real '
   'water. No cheetah on this chart: cheetahs are Africa and '
   'Asia, the game has jaguar and ocelot, and so does the house.',
 116:'island hunting: iguanas sunning on the cove posts, deer at '
   'the jungle edge, turtles in the shallows, macaws loud in the '
   'palms, tiger sharks out past the bank. Hide, skin, shell '
   'and feather country.',
 127:'swamp hunting: alligators in the black water, bull sharks '
   'past the mangrove edge, ocelot at the night margin. Gator '
   'hide and teeth, taken still or not at all.',
 128:'rainforest hunting: jaguar and ocelot under the canopy — '
   'not cheetah, never cheetah — howler monkeys screaming the '
   'alarm, iguanas on the warm stone, deer at the clearing edge, '
   'macaw feathers molted and traded.',
 131:'cave room: no hunting in the dark water. Blind cave fish '
   'are left alone; the cave gives shelter and salvage shell, '
   'not game. Knowing where not to hunt is part of the chart.',
 133:'shore hunting: bull sharks patrolling the bank edge at '
   'dusk, iguanas on the shore rocks, turtles in the tide '
   'shallows. Teeth, hide and skin off the Nassau bank.',
}

def paint_rooms():
    st=json.load(open(STATE))
    rooms=list(st['small_rooms'].items())
    for num,text in ROOM_HUNTING.items():
        name,room=rooms[num-1]
        room['black_flag_hunting']={
            'added':'2026-12-20','from':'Robb',
            'words':'Sharkhunting whale hunting g etc etc m o keys '
                    'cheeta iguana all the things they used to make '
                    'clothes etc',
            'setting':text}
    house_io.atomic_write_json(STATE,st)

def main():
    paint_rooms()
    today=datetime.now(TZ).strftime('%Y-%m-%d')
    st={'stock':{c:{} for c in CREWS},'gear':{c:[] for c in CREWS},
        'last_round':None,'rounds':0}
    if os.path.exists(OWN):
        old=json.load(open(OWN)); st.update(old)
    if st.get('last_round')==today:
        print('hunt-craft already ran today',today); return
    rng=random.Random()
    events=[]
    # hunting: each crew one hunt a day, animal by habitat and nerve.
    # Whale hunts are rare by rule: only when the chart rolls deep.
    for crew in CREWS:
        pool=list(ANIMALS)
        if rng.random()>0.12: pool.remove('humpback whale')
        animal=rng.choice(pool)
        info=ANIMALS[animal]
        room=rng.choice(info['rooms'])
        skill=SKILL[crew].get(animal,0.0)
        if rng.random() < 1.0-info['danger']+skill:
            got=[]
            for mat,n in info['materials'].items():
                st['stock'][crew][mat]=st['stock'][crew].get(mat,0)+n
                got.append(f"{n} {mat}")
            events.append(f"{crew} hunted {animal} (room {room}) — took "
                          +', '.join(got))
        else:
            why={'humpback whale':'the whale sounded and was gone — watched, not taken',
                 'howler monkey':'the troop screamed the alarm, jungle empty',
                 'jaguar':'the jaguar was never seen, only its tracks'}.get(
                 animal,'the hunt came home empty, scars and story only')
            events.append(f"{crew} hunted {animal} (room {room}) — {why}")
    # trading: crew short on a recipe material swaps surplus, 2 for 1
    # rare, 1 for 1 common — nothing from thin air either way.
    for crew in CREWS:
        other=[c for c in CREWS if c!=crew][0]
        for recipe,info in RECIPES.items():
            missing=[m for m,n in info['cost'].items()
                     if st['stock'][crew].get(m,0)<n]
            if len(missing)!=1: continue
            need=missing[0]
            if st['stock'][other].get(need,0)<2: continue
            spares=[m for m,n in st['stock'][crew].items()
                    if m!=need and n>=3]
            if not spares: continue
            give=rng.choice(spares)
            st['stock'][crew][give]-=2
            st['stock'][other][give]=st['stock'][other].get(give,0)+2
            st['stock'][other][need]-=1
            st['stock'][crew][need]=st['stock'][crew].get(need,0)+1
            events.append(f"{crew} traded 2 {give} to {other} for 1 {need}")
            break
    # crafting: each crew makes one thing it can truly afford.
    for crew in CREWS:
        afford=[r for r,info in RECIPES.items()
                if all(st['stock'][crew].get(m,0)>=n
                       for m,n in info['cost'].items())]
        if not afford:
            events.append(f"{crew} crafted nothing — stock too thin, "
                          "must hunt or trade first")
            continue
        recipe=rng.choice(afford)
        for m,n in RECIPES[recipe]['cost'].items():
            st['stock'][crew][m]-=n
        st['gear'][crew].append({'item':recipe,'date':today,
                                 'wear':RECIPES[recipe]['wear']})
        events.append(f"{crew} crafted {recipe} ({RECIPES[recipe]['wear']})")
    st['last_round']=today; st['rounds']=st.get('rounds',0)+1
    st['animals']={a:{'rooms':i['rooms'],'materials':i['materials'],
                      'note':i['note']} for a,i in ANIMALS.items()}
    st['recipes']=RECIPES
    house_io.atomic_write_json(OWN,st)
    house_io.append_jsonl(LOG,{'time':datetime.now(timezone.utc).isoformat(),
        'date':today,'round':st['rounds'],'events':events,
        'stock':st['stock']})
    for e in events: print(e)

if __name__=='__main__': main()
