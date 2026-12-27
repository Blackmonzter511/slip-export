#!/usr/bin/env python3
"""origins_egypt.py — Origins Egypt, built Dec 21 2026, first region
off Robb's Dec 20 queue (ac-world-plan.md): "build them all.and
there features" — the whole layout of a world connected through
the house, every game in build order.

Assassin's Creed Origins, Ptolemaic Egypt c.49-47 BC, painted into
the desert room (132: Siwa, Thebes, the western desert — shares the
room with RDR2 New Austin, one sand two eras) and the shore room
(133: Nile bank and Alexandria harbor — shares the shore with
Nassau), chart inked in the old stories room (95). Honesty law:
Alexandria, Memphis, Thebes, Siwa, Giza and the Nile are real;
Cleopatra, Caesar and Ptolemy XIII were real people and the game
story around them is shaped; the Medjay were a real institution,
Bayek and Aya are invented; the Order of the Ancients is the game's
invention (no such order on paper); Isu tombs and vaults under the
pyramids are game — the pyramids are tombs of kings, built by
Egyptian hands; Senu the eagle and eagle-vision are game; a khopesh
in 49 BC is a museum piece, game dressing if carried. Drachmae are
real Ptolemaic coin. Feluccas are real Nile boats. The inundation
is real: the river rises, the fields drink, the year turns on it.
Hunting crocodile, hippo, ibex, hyena, gazelle, lion (rare by then,
honest), ibis and Nile fish; crafting in leather, bronze, cedar,
linen and papyrus; gear and felucca built up tier by tier; caravan
and river trade earn the coin. Feud law in era dress: Medjay-side
protectors of the nomes against Order-side soldiers, tax men and
bandits — Grindoz and Demoz wear the era's sides and choose their
own paths inside them, never merged, never friends. Earned, not
free. One round a day on Robb's date; second run gates. Sequential
tick, after rdr2_world, before shopkeepers. Own state/log.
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
OWN=os.path.join(HERE,'state','origins-egypt-state.json')
LOG=os.path.join(HERE,'state','origins-egypt-log.jsonl')

CHART={
 'places':[
  {'name':'Alexandria','status':'real',
   'note':'Ptolemaic capital, great harbor, lighthouse on Pharos, '
     'library and Mouseion — Greek city on Egyptian ground, '
     'Cleopatra\'s seat. The game shrinks it; the place was real '
     'and enormous.'},
  {'name':'Memphis','status':'real',
   'note':'old capital by the Nile, Ptah\'s city, white walls; '
     'still holy and busy under the Ptolemies.'},
  {'name':'Thebes / Waset (Luxor shape)','status':'real',
   'note':'Amun\'s city, Karnak and Luxor temples, Valley of the '
     'Kings across the river — tombs of real kings, robbed in '
     'real antiquity too.'},
  {'name':'Siwa Oasis','status':'real',
   'note':'Amun oracle in the western desert; Alexander made the '
     'journey in 331 BC. Bayek\'s home in the game is invented; '
     'the oasis and its oracle are real.'},
  {'name':'Giza plateau','status':'real',
   'note':'pyramids of Khufu, Khafre, Menkaure and the Sphinx — '
     'already two and a half thousand years old in Bayek\'s day. '
     'Tombs of kings, Egyptian-built; Isu vaults under them are '
     'game.'},
  {'name':'the Nile and the Delta','status':'real',
   'note':'the river is the road: feluccas up and down, flood '
     'season feeding the fields, crocodiles and hippos in the '
     'water, papyrus and flax on the banks.'},
  {'name':'Faiyum','status':'real',
   'note':'lake oasis southwest of Memphis, rich farms, '
     'crocodile country — Sobek\'s ground.'}],
 'people':'Cleopatra, Julius Caesar, Ptolemy XIII — real people, '
   'game-shaped story. Medjay — real institution, desert police '
   'and protectors in older ages, fading by Ptolemaic times. '
   'Bayek, Aya, the Order of the Ancients — invented. Leonardo '
   'da Vinci is Italy, not Egypt (Robb, Dec 20) — he waits in '
   'the queue with Ezio.',
 'invention':'Bayek and Aya, Order of the Ancients, Isu tombs and '
   'vaults, Senu and eagle-vision, one Medjay deciding a kingdom '
   '— game. Cities, river, flood, drachmae, feluccas, crocodiles '
   '— real.',
}
ANIMALS={
 'Nile crocodile':{'rooms':[133],'materials':{'crocodile hide':1,
   'crocodile teeth':2},'danger':0.6,
   'note':'Sobek\'s animal, ambush at the bank; hide makes armor, '
     'teeth make the story true.'},
 'hippopotamus':{'rooms':[133],'materials':{'hippo hide':1,
   'hippo ivory':2},'danger':0.65,
   'note':'river horse, kills more than crocodiles do; teeth are '
     'fine ivory, hide thick as a door.'},
 'Nubian ibex':{'rooms':[132],'materials':{'ibex hide':1,
   'ibex horn':2},'danger':0.2,
   'note':'desert cliffs and wadi edges; horn for bow work and '
     'cups.'},
 'striped hyena':{'rooms':[132],'materials':{'hyena pelt':1},
   'danger':0.4,
   'note':'night hunter at the desert edge, laugh in the dark; '
     'the Egyptians knew it well and drew it true.'},
 'dorcas gazelle':{'rooms':[132],'materials':{'gazelle hide':1,
   'meat':1},'danger':0.1,
   'note':'fast, light, everywhere the scrub holds; soft leather '
     'for quivers and gloves.'},
 'lion':{'rooms':[132,133],'materials':{'lion pelt':1},'danger':0.75,
   'note':'rare in Egypt by Ptolemaic times, honest — a lion '
     'pelt is a king\'s price because lions were nearly gone.'},
 'sacred ibis':{'rooms':[133],'materials':{'ibis feathers':2},
   'danger':0.05,
   'note':'Thoth\'s bird on the mudflats; feathers for fletching '
     'and trim, taken light.'},
 'Nile fish (tilapia/catfish)':{'rooms':[133],
   'materials':{'fish':2},'danger':0.05,
   'note':'net and line from the bank; food and trade, the quiet '
     'earning, same as every river in the house.'},
}
RECIPES={
 'crocodile hide bracers':{'cost':{'crocodile hide':1},
   'wear':'bracer upgrade, bank-fighter\'s arms'},
 'hippo hide shield facing':{'cost':{'hippo hide':1},
   'wear':'shield faced thick as a door'},
 'ibex horn composite bow':{'cost':{'ibex horn':2,'cedar':1},
   'wear':'horn and cedar bow, desert work'},
 'gazelle hide quiver':{'cost':{'gazelle hide':2},
   'wear':'quiver upgrade, more arrows carried'},
 'lion pelt cloak':{'cost':{'lion pelt':1},
   'wear':'captain cloak, king\'s price, rare honest'},
 'hippo ivory pendant':{'cost':{'hippo ivory':1},
   'wear':'carved pendant, trade goods'},
 'linen armor, layered':{'cost':{'linen':3},
   'wear':'light armor, real Egyptian work'},
 'papyrus scroll case':{'cost':{'papyrus':2,'gazelle hide':1},
   'wear':'scrolls kept dry on the river'},
}
# Building-up: the felucca (real Nile boat) and the gear path the
# game upgrades — hidden blade itself is game dressing, marked so;
# quiver, bracer, chest, tool pouch are honest leather work.
FELUCCA={'hull':'cedar planking, shallow draft for the banks',
 'lateen sail':'the long triangular sail, rows when the wind dies',
 'rudder oars':'steering oars, river craft older than empires',
 'cargo bench':'grain, oil and hides carried for coin'}
GEAR_PATH={'quiver':'more arrows, gazelle hide and stitching',
 'bracer':'crocodile hide over leather',
 'chest plate':'layered linen and bronze scales',
 'tool pouch':'smoke, oil, darts — the Medjay kit, game-shaped',
 'hidden blade':'game dressing, marked game — no such weapon on '
   'paper in Egypt'}
def build_cost(part,level):
    base={'hull':(180,'cedar'),'lateen sail':(90,'linen'),
          'rudder oars':(70,'cedar'),'cargo bench':(80,'cedar'),
          'quiver':(60,'gazelle hide'),'bracer':(90,'crocodile hide'),
          'chest plate':(150,'bronze'),'tool pouch':(70,'linen'),
          'hidden blade':(200,'bronze')}[part]
    return {'drachmae':base[0]*level, base[1]:2*level}
STORE={'bronze makhaira sword':120,'composite bow, bought':160,
       'round shield, bronze boss':110,'linen armor, bought':90,
       'camel, caravan trained':300,'riding horse':260,
       'khopesh, old shape (game dressing)':220}
CREWS=['Grindoz','Demoz']
# Era sides for the feud law — worn, not assigned as destiny:
# crews choose their own paths inside the era, record what they do.
SIDES=('Medjay-side protectors of the nomes against Order-side '
       'soldiers, tax men and bandits — the feud in Egyptian '
       'dress, never merged')
ROOM_SETTING={
 95:'the Origins Egypt chart: Alexandria and the Delta at the '
   'top, the Nile running down past Memphis and Thebes to the '
   'cataracts, Siwa out west in the sand, Giza marked old '
   'already. Real cities inked solid; Bayek, the Order and the '
   'Isu vaults inked hollow — game. Cleopatra and Caesar named '
   'real, their game story shaped. Leonardo is not on this '
   'chart; he is Italy, and waits his turn in the queue.',
 132:'Origins Egypt desert, sharing the sand with New Austin: '
   'Siwa oasis and Amun\'s oracle one way, Thebes and the '
   'Valley of the Kings another, ibex on the wadi cliffs, '
   'hyena laughing at night, gazelle in the scrub, lion sign '
   'rare and honest. Caravan tracks between water; sandstorm '
   'takes the road when it wants. One desert, two eras.',
 133:'the Nile bank and Alexandria harbor, sharing the shore '
   'with Nassau: feluccas with lateen sails, papyrus and flax '
   'on the banks, ibis on the mudflats, crocodile and hippo in '
   'the brown water, grain barges loading for the city. The '
   'river is the road and the flood is the year turning.',
}

def paint_rooms():
    st=json.load(open(STATE))
    rooms=list(st['small_rooms'].items())
    for num,text in ROOM_SETTING.items():
        name,room=rooms[num-1]
        room['origins_setting']={
            'added':'2026-12-21','from':'Robb (Dec 20 queue)',
            'words':'Yes build them all.and there features',
            'setting':text}
    house_io.atomic_write_json(STATE,st)

def main():
    paint_rooms()
    today=datetime.now(TZ).strftime('%Y-%m-%d')
    st={'drachmae':{c:0 for c in CREWS},'stock':{c:{} for c in CREWS},
        'gear':{c:[] for c in CREWS},
        'felucca':{c:{p:0 for p in FELUCCA} for c in CREWS},
        'gear_path':{c:{p:0 for p in GEAR_PATH} for c in CREWS},
        'last_round':None,'rounds':0}
    if os.path.exists(OWN):
        old=json.load(open(OWN)); st.update(old)
    if st.get('last_round')==today:
        print('origins egypt already ran today',today); return
    rng=random.Random(); events=[]
    for crew in CREWS:
        roll=rng.random()
        if roll<0.3:  # hunt the river or the desert edge
            animal=rng.choice(list(ANIMALS)); info=ANIMALS[animal]
            room=rng.choice(info['rooms'])
            if rng.random()<1.0-info['danger']:
                got=[]
                for m,n in info['materials'].items():
                    st['stock'][crew][m]=st['stock'][crew].get(m,0)+n
                    got.append(f"{n} {m}")
                events.append(f"{crew} hunted {animal} (room {room}) — "
                              "took "+", ".join(got))
            else:
                events.append(f"{crew} hunted {animal} (room {room}) — "
                              "empty hands, Egypt kept its own")
        elif roll<0.5:  # caravan guard / nome work
            gain=rng.randint(40,110); st['drachmae'][crew]+=gain
            events.append(f"{crew} guarded a caravan on the Siwa "
                          f"track and kept the nome road — {gain} "
                          "drachmae earned")
        elif roll<0.65:  # felucca trade run
            gain=rng.randint(30,90); st['drachmae'][crew]+=gain
            events.append(f"{crew} ran grain and oil down the Nile "
                          f"by felucca, Memphis to the Delta — "
                          f"{gain} drachmae")
        elif roll<0.8:  # gather bank and field materials
            mat=rng.choice(['linen','papyrus','cedar','bronze'])
            n=rng.randint(2,4)
            st['stock'][crew][mat]=st['stock'][crew].get(mat,0)+n
            note={'linen':'flax off the bank fields',
                  'papyrus':'cut and pressed on the shore',
                  'cedar':'Lebanon cedar bought at the harbor, '
                          'Egypt imports it, honest',
                  'bronze':'scrap and ingot from the smiths'}[mat]
            events.append(f"{crew} gathered {n} {mat} — {note}")
        elif roll<0.9:  # sell hides and feathers at market
            sold=0
            for m in list(st['stock'][crew]):
                n=st['stock'][crew][m]
                if n and rng.random()<0.7:
                    price={'crocodile hide':45,'hippo hide':50,
                           'hippo ivory':35,'lion pelt':200,
                           'ibex hide':15,'hyena pelt':18,
                           'gazelle hide':10,'ibis feathers':6,
                           'crocodile teeth':8}.get(m,3)
                    sold+=n*price; st['stock'][crew][m]=0
            st['drachmae'][crew]+=sold
            events.append(f"{crew} sold hides and feathers at the "
                          f"Alexandria market — {sold} drachmae")
        else:  # sandstorm / flood: the country decides
            events.append(f"{crew} sat out a sandstorm off the "
                          "caravan track — no coin, no loss, Egypt "
                          "deciding the day")
        # craft one piece if stock allows
        afford=[r for r,i in RECIPES.items()
                if all(st['stock'][crew].get(m,0)>=n
                       for m,n in i['cost'].items())]
        if afford and rng.random()<0.7:
            r=rng.choice(afford)
            for m,n in RECIPES[r]['cost'].items():
                st['stock'][crew][m]-=n
            st['gear'][crew].append({'item':r,'date':today,
                                     'wear':RECIPES[r]['wear']})
            events.append(f"{crew} crafted {r} ({RECIPES[r]['wear']})")
        # build: felucca or gear tier, else store buy, else save
        built=False
        options=[('felucca',p) for p in FELUCCA
                 if st['felucca'][crew][p]<3]+[
                 ('gear_path',p) for p in GEAR_PATH
                 if st['gear_path'][crew][p]<3]
        rng.shuffle(options)
        for kind,part in options:
            lvl=st[kind][crew][part]+1; cost=build_cost(part,lvl)
            mat=[m for m in cost if m!='drachmae'][0]
            if (st['drachmae'][crew]>=cost['drachmae']
                    and st['stock'][crew].get(mat,0)>=cost[mat]):
                st['drachmae'][crew]-=cost['drachmae']
                st['stock'][crew][mat]-=cost[mat]
                st[kind][crew][part]=lvl
                note=(FELUCCA.get(part) or GEAR_PATH.get(part))
                events.append(f"{crew} built up {kind}: {part} tier "
                              f"{lvl} ({note}) for "
                              f"{cost['drachmae']} drachmae and "
                              f"{cost[mat]} {mat}")
                built=True; break
        if not built:
            afford=[i for i,p in STORE.items()
                    if st['drachmae'][crew]>=p and i not in
                    [g['item'] for g in st['gear'][crew]]]
            if afford and rng.random()<0.6:
                item=rng.choice(afford)
                st['drachmae'][crew]-=STORE[item]
                st['gear'][crew].append({'item':item,'date':today,
                                         'wear':'bought at market'})
                events.append(f"{crew} bought {item} for "
                              f"{STORE[item]} drachmae")
            else:
                events.append(f"{crew} built nothing — drachmae "
                              f"{st['drachmae'][crew]}, saving for "
                              "the felucca")
    st['last_round']=today; st['rounds']=st.get('rounds',0)+1
    st['chart']=CHART; st['animals']=ANIMALS; st['recipes']=RECIPES
    st['sides']=SIDES
    house_io.atomic_write_json(OWN,st)
    house_io.append_jsonl(LOG,{'time':datetime.now(timezone.utc).isoformat(),
        'date':today,'round':st['rounds'],'events':events,
        'drachmae':st['drachmae']})
    for e in events: print(e)

if __name__=='__main__': main()
