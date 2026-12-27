#!/usr/bin/env python3
"""odyssey_greece.py — Odyssey Greece, built Dec 22 2026, second
region off Robb's Dec 20 queue (ac-world-plan.md): "build them
all.and there features" — the whole layout of a world connected
through the house, every game in build order.

Assassin's Creed Odyssey, Greece in the Peloponnesian War
(431-404 BC), painted into the island room (116: Kephallonia,
Delos and the Aegean chain — shares the island with Great Inagua),
the shore room (133: Piraeus and the Attic coast, Corinth's
isthmus — shares the shore with Nassau and the Nile bank) and the
volcanic room (134: Thera's caldera, black rock and sulfur — the
room held as itself until this build), chart inked in the old
stories room (95). Honesty law: Athens, Sparta, Corinth, Delphi,
Delos, Olympia, Kephallonia and Thera are real; the war is real;
Pericles, Socrates, Alcibiades, Brasidas and Leonidas (a
generation earlier, Thermopylae 480 BC) were real people and the
game story around them is shaped; hoplites, triremes, mercenaries
(misthioi) and the Athenian owl drachmae are real; Kassandra and
Alexios are invented, the Cult of Kosmos is the game's invention
(no such cult on paper), the Spear of Leonidas and every Isu
artifact are game, and the mythical creatures — Minotaur, Cyclops,
Medusa, Sphinx — are game wearing Isu, marked so; the tales
themselves are real old stories, the beasts never walked. Atlantis
is Plato's story and the game's vault, marked game. Thera's
eruption (c.1600 BC) is real and older than every city on this
chart. Hunting boar, deer, wolf, bear (rare in the south, honest),
kri-kri goat, shark and octopus; crafting in bronze, iron, olive
wood, leather, linen and Melos obsidian; drachmae earned by
mercenary contract, olive-oil and wine trade, market sales;
trireme and misthios gear built up tier by tier — the ship's name
Adrestia is game, the trireme is real. Feud law in era dress:
Athens-side league men against Sparta-side Peloponnesian men,
mercenary work taken on either side of the war — Grindoz and
Demoz wear the era's sides and choose their own paths inside
them, never merged, never friends. Earned, not free. One round a
day on Robb's date; second run gates. Sequential tick, after
origins_egypt, before shopkeepers. Own state/log.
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
OWN=os.path.join(HERE,'state','odyssey-greece-state.json')
LOG=os.path.join(HERE,'state','odyssey-greece-log.jsonl')

CHART={
 'places':[
  {'name':'Athens and Piraeus','status':'real',
   'note':'the city and its harbor, long walls between them, '
     'Acropolis and Parthenon new in Pericles\' day; owl '
     'tetradrachmae minted here paid for the war. The game '
     'shrinks it; the place was real and enormous.'},
  {'name':'Sparta / Laconia','status':'real',
   'note':'the other pole of the war: hoplite city on the '
     'Eurotas, no walls, kings and ephors. Leonidas was real '
     'and died at Thermopylae in 480 BC, a generation before '
     'this chart — his spear as a magic heirloom is game.'},
  {'name':'Corinth and the isthmus','status':'real',
   'note':'rich trading city astride the land bridge between '
     'the Peloponnese and the rest of Greece; ships hauled '
     'across the diolkos track, real work.'},
  {'name':'Delphi','status':'real',
   'note':'Apollo\'s oracle on Parnassus, panhellenic sanctuary '
     'both sides consulted and bribed; the Pythia was a real '
     'institution, her game visions are shaped.'},
  {'name':'Delos','status':'real',
   'note':'Apollo and Artemis\' birthplace island, treasury of '
     'the Athenian league before it moved to Athens; small, '
     'holy, and rich.'},
  {'name':'Kephallonia','status':'real',
   'note':'big Ionian island off the west coast — the game '
     'starts its invented misthios here; the island, its '
     'mountains and its goats are real.'},
  {'name':'Thera (Santorini shape)','status':'real',
   'note':'the caldera island: a volcano that blew itself '
     'apart c.1600 BC, a thousand years before the war, and '
     'left the ring of black cliffs. Plato\'s Atlantis tale '
     'and the game\'s Isu vault under it are story, marked '
     'game.'},
  {'name':'Olympia','status':'real',
   'note':'Zeus\' sanctuary and the games, held even in wartime '
     'under sacred truce; the statue of Zeus was real and is '
     'lost.'}],
 'people':'Pericles, Socrates, Alcibiades, Brasidas, Leonidas — '
   'real people, game-shaped story. Hoplites, trireme rowers, '
   'misthioi mercenaries — real kinds of men. Kassandra, '
   'Alexios, the Cult of Kosmos — invented.',
 'invention':'Kassandra and Alexios, Cult of Kosmos, Spear of '
   'Leonidas, Isu artifacts and Atlantis vault, Minotaur, '
   'Cyclops, Medusa and Sphinx as Isu beasts, Ikaros and '
   'eagle-vision — game. Cities, war, triremes, owls, olive '
   'oil, obsidian, the caldera — real.',
}
ANIMALS={
 'wild boar':{'rooms':[116,133],'materials':{'boar hide':1,
   'boar tusk':2},'danger':0.45,
   'note':'Calydonian boar country in the tales; the real one '
     'charges low and means it, hide thick, tusks for trim.'},
 'red deer':{'rooms':[116,133],'materials':{'deer hide':1,
   'meat':2,'antler':1},'danger':0.15,
   'note':'Artemis\' animal in the hills; hide for quivers, '
     'antler for grips, meat for the crew.'},
 'gray wolf':{'rooms':[133],'materials':{'wolf pelt':1},
   'danger':0.4,
   'note':'packs in the northern hills and the Taygetos; '
     'Apollo Lykeios, the wolf god, keeps the name honest.'},
 'brown bear':{'rooms':[133],'materials':{'bear pelt':1},
   'danger':0.7,
   'note':'rare in the south by war years, honest — bears '
     'held the Pindus and the north; a pelt prices like it.'},
 'kri-kri goat':{'rooms':[116,134],'materials':{'goat hide':1,
   'goat horn':2},'danger':0.2,
   'note':'wild goat of the island cliffs, Crete\'s kri-kri '
     'the famous one; horn for bow work, hide for waterskins.'},
 'great white shark':{'rooms':[116,133],
   'materials':{'shark hide':1,'shark teeth':2},'danger':0.65,
   'note':'the Aegean has them and always did; teeth drilled '
     'for pendants, hide rough as a file.'},
 'octopus':{'rooms':[116,133,134],
   'materials':{'octopus':2},'danger':0.05,
   'note':'pot and spear off the rocks; food and trade, the '
     'quiet earning, same as every shore in the house.'},
 'Aegean fish (bream/mackerel)':{'rooms':[116,133],
   'materials':{'fish':2},'danger':0.05,
   'note':'net from the boat, garum in the making; the sea '
     'feeds the islands when the fields cannot.'},
}
RECIPES={
 'boar hide cuirass lining':{'cost':{'boar hide':2},
   'wear':'cuirass lined thick, spear-work padding'},
 'deer hide quiver':{'cost':{'deer hide':2},
   'wear':'quiver upgrade, more arrows carried'},
 'wolf pelt cloak':{'cost':{'wolf pelt':1},
   'wear':'winter cloak, Taygetos warmth'},
 'bear pelt captain cloak':{'cost':{'bear pelt':1},
   'wear':'captain cloak, rare honest, king\'s price'},
 'obsidian blade':{'cost':{'obsidian':2,'olive wood':1},
   'wear':'Melos obsidian edge, sharper than bronze, brittle '
     'honest'},
 'bronze greaves, fitted':{'cost':{'bronze':2,'deer hide':1},
   'wear':'hoplite greaves over leather'},
 'linen linothorax':{'cost':{'linen':3},
   'wear':'layered linen armor, real Greek work'},
 'shark tooth pendant':{'cost':{'shark teeth':2},
   'wear':'drilled teeth on a cord, trade goods'},
}
# Building-up: the trireme (real ship, three banks of oars; the
# game's Adrestia name and its upgrade ladder are game dressing,
# marked so) and the misthios gear path.
TRIREME={'hull':'pine and fir planking, shell-first, light and fast',
 'bronze ram':'the waterline ram, cast bronze — real weapon, '
   'real ship-killer',
 'sail':'square linen sail, struck before battle, rowers decide',
 'oar benches':'three banks of oars, a hundred and seventy '
   'rowers in truth, house crew in the rooms',
 'figurehead':'painted eyes on the bow, ward and warning both'}
GEAR_PATH={'spear':'ash shaft, bronze head — the Spear of '
   'Leonidas itself is game, marked game',
 'bow':'olive wood and horn, island work',
 'cuirass':'bronze over linen, hoplite weight',
 'greaves':'bronze shin guards, fitted',
 'misthios kit':'poison, fire arrows, traps — game-shaped, '
   'marked so'}
def build_cost(part,level):
    base={'hull':(200,'olive wood'),'bronze ram':(220,'bronze'),
          'sail':(100,'linen'),'oar benches':(120,'olive wood'),
          'figurehead':(60,'olive wood'),
          'spear':(80,'bronze'),'bow':(90,'goat horn'),
          'cuirass':(180,'bronze'),'greaves':(90,'bronze'),
          'misthios kit':(70,'linen')}[part]
    return {'drachmae':base[0]*level, base[1]:2*level}
STORE={'bronze xiphos sword':130,'dory spear, bought':110,
       'hoplite aspis shield':150,'linen linothorax, bought':100,
       'war horse, Thessalian':320,'riding horse':240,
       'Spear of Leonidas, replica (game dressing)':260}
CREWS=['Grindoz','Demoz']
# Era sides for the feud law — worn, not assigned as destiny:
# crews choose their own paths inside the era, record what they do.
SIDES=('Athens-side league men against Sparta-side Peloponnesian '
       'men, mercenary contracts taken on either side of the war '
       '— the feud in Greek dress, never merged')
ROOM_SETTING={
 95:'the Odyssey Greece chart: Athens and Piraeus at the '
   'center, Sparta down the Peloponnese, Corinth on the '
   'isthmus, Delphi up Parnassus, Delos and the Aegean chain '
   'east, Kephallonia west, Thera\'s black ring south. Real '
   'cities and a real war inked solid; Kassandra, the Cult of '
   'Kosmos, the Spear and the Isu beasts inked hollow — game. '
   'Pericles, Socrates and Leonidas named real, their game '
   'story shaped.',
 116:'Odyssey Greece islands, sharing the island with Great '
   'Inagua: Kephallonia\'s mountains one way, Delos holy and '
   'small another, kri-kri goats on the cliffs, boar in the '
   'scrub, octopus pots off the rocks, triremes beached at '
   'night the way real crews did. One island room, two seas.',
 133:'Piraeus and the Attic coast, sharing the shore with '
   'Nassau and the Nile bank: long walls running to Athens, '
   'owl drachmae changing hands, olive oil and wine jars '
   'loading, hoplites drilling on the flat, wolf sign toward '
   'the hills. Three eras, one shore, none of them merged.',
 134:'Thera\'s caldera, the volcanic room held as itself '
   'until Greece was built: black cliffs in a ring, sulfur '
   'in the air, pumice and obsidian on the shore, hot springs '
   'at the waterline. The eruption is real and older than '
   'every city on the chart; Atlantis under it is Plato\'s '
   'story and the game\'s vault — marked game, never claimed.',
}

def paint_rooms():
    st=json.load(open(STATE))
    rooms=list(st['small_rooms'].items())
    for num,text in ROOM_SETTING.items():
        name,room=rooms[num-1]
        room['odyssey_setting']={
            'added':'2026-12-22','from':'Robb (Dec 20 queue)',
            'words':'Yes build them all.and there features',
            'setting':text}
    house_io.atomic_write_json(STATE,st)

def main():
    paint_rooms()
    today=datetime.now(TZ).strftime('%Y-%m-%d')
    st={'drachmae':{c:0 for c in CREWS},'stock':{c:{} for c in CREWS},
        'gear':{c:[] for c in CREWS},
        'trireme':{c:{p:0 for p in TRIREME} for c in CREWS},
        'gear_path':{c:{p:0 for p in GEAR_PATH} for c in CREWS},
        'last_round':None,'rounds':0}
    if os.path.exists(OWN):
        old=json.load(open(OWN)); st.update(old)
    if st.get('last_round')==today:
        print('odyssey greece already ran today',today); return
    rng=random.Random(); events=[]
    for crew in CREWS:
        roll=rng.random()
        if roll<0.3:  # hunt the hills or the water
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
                              "empty hands, Greece kept its own")
        elif roll<0.5:  # mercenary contract, either side
            side=rng.choice(['Athens-side','Sparta-side'])
            gain=rng.randint(50,120); st['drachmae'][crew]+=gain
            events.append(f"{crew} took a {side} mercenary "
                          f"contract in the war — {gain} drachmae "
                          "in owls")
        elif roll<0.65:  # olive oil and wine trade run
            gain=rng.randint(30,90); st['drachmae'][crew]+=gain
            events.append(f"{crew} ran olive oil and wine jars "
                          f"island to island by trireme — "
                          f"{gain} drachmae")
        elif roll<0.8:  # gather island and forge materials
            mat=rng.choice(['olive wood','bronze','iron','linen',
                            'obsidian'])
            n=rng.randint(2,4)
            st['stock'][crew][mat]=st['stock'][crew].get(mat,0)+n
            note={'olive wood':'cut and seasoned off the groves',
                  'bronze':'ingot from the smiths, tin shipped in, '
                           'honest',
                  'iron':'bloom iron worked down at the forge',
                  'linen':'flax off the coastal fields',
                  'obsidian':'Melos black glass, knapped at the '
                             'shore'}[mat]
            events.append(f"{crew} gathered {n} {mat} — {note}")
        elif roll<0.9:  # sell hides and teeth at market
            sold=0
            for m in list(st['stock'][crew]):
                n=st['stock'][crew][m]
                if n and rng.random()<0.7:
                    price={'boar hide':25,'deer hide':15,
                           'wolf pelt':35,'bear pelt':220,
                           'goat hide':10,'shark hide':30,
                           'boar tusk':8,'shark teeth':6,
                           'antler':7}.get(m,3)
                    sold+=n*price; st['stock'][crew][m]=0
            st['drachmae'][crew]+=sold
            events.append(f"{crew} sold hides and teeth at the "
                          f"Piraeus market — {sold} drachmae")
        else:  # meltemi wind: the Aegean decides
            events.append(f"{crew} sat out the meltemi off Delos — "
                          "no coin, no loss, the Aegean deciding "
                          "the day")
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
        # build: trireme or gear tier, else store buy, else save
        built=False
        options=[('trireme',p) for p in TRIREME
                 if st['trireme'][crew][p]<3]+[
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
                note=(TRIREME.get(part) or GEAR_PATH.get(part))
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
                              "the trireme")
    st['last_round']=today; st['rounds']=st.get('rounds',0)+1
    st['chart']=CHART; st['animals']=ANIMALS; st['recipes']=RECIPES
    st['sides']=SIDES
    house_io.atomic_write_json(OWN,st)
    house_io.append_jsonl(LOG,{'time':datetime.now(timezone.utc).isoformat(),
        'date':today,'round':st['rounds'],'events':events,
        'drachmae':st['drachmae']})
    for e in events: print(e)

if __name__=='__main__': main()
