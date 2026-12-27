#!/usr/bin/env python3
"""ac1_holy_land.py — AC1 Holy Land, built Dec 23 2026, third
region off Robb's Dec 20 queue (ac-world-plan.md): "build them
all.and there features" — the whole layout of a world connected
through the house, every game in build order.

Assassin's Creed (2007), the Holy Land in the Third Crusade,
1191, painted into the desert room (132: Masyaf's hill country,
the Kingdom roads, Damascus and Jerusalem approaches — shares
the sand with New Austin and Siwa) and the cave room (131:
cisterns, tombs and under-roads below the cities — shares the
dark with the cenote), chart inked in the old stories room
(95), Acre's harbor reaching the shore room (133) by road.
Honesty law: Jerusalem, Acre, Damascus and Masyaf are real;
the Third Crusade is real — Acre's siege 1189-1191, Arsuf
1191; Saladin, Richard I, Conrad of Montferrat and Rashid
ad-Din Sinan, the real Nizari lord of Masyaf men called the
Old Man of the Mountain, were real people and the game story
around them is shaped; Reynald of Chatillon was real and
already dead at Hattin in 1187, before this chart; Templars
and Hospitallers were real orders, their game conspiracy is
invention; Altair and Al Mualim are invented, the Apple of
Eden and every Isu piece are game, eagle-vision and the
hidden blade as shown are game dressing. The Leap of Faith
comes in here first in build order, Robb Dec 22 2026: "I like
the idea of the free fall the assains did in games" / "Or
water" / "Leap of faith was cool" — viewpoint first, see the
region whole, then the free fall to hay below (water where a
region has it, hay and leaf carts inland). Game tradition,
not real history: no hay cart saves a man off a minaret, and
the 1191 Masyaf leap echoes the old Hashshashin devotion
story — story marked story, record marked record. Crews
choose: nobody is scripted to leap, a leap is a deed of trust
logged when a crew member actually takes one, first leap in
the region named. Hunting mountain gazelle, Nubian ibex,
wild boar, striped hyena, Arabian wolf (rare, honest), hare
and partridge; crafting in Damascus steel, leather, cedar,
linen, horn and glass; dirham economy from caravan escort,
bureau courier work, olive-oil and glass trade; Masyaf
bureau and gear built up tier by tier. Feud law in era
dress: Crusader Kingdom men against Ayyubid men, bureau work
taken between them — Grindoz and Demoz wear the era's sides
and choose their own paths inside them, never merged, never
friends, and they leap their own sides, never catch each
other. Earned, not free. One round a day on Robb's date;
second run gates. Sequential tick, after odyssey_greece,
before shopkeepers. Own state/log.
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
OWN=os.path.join(HERE,'state','ac1-holy-land-state.json')
LOG=os.path.join(HERE,'state','ac1-holy-land-log.jsonl')

CHART={
 'places':[
  {'name':'Masyaf','status':'real',
   'note':'the Nizari fortress town in the Syrian hills, '
     'Rashid ad-Din Sinan\'s seat — the real Old Man of the '
     'Mountain. The game\'s Brotherhood castle and its leap '
     'platform are shaped on it; the hill and the fortress '
     'were real.'},
  {'name':'Jerusalem','status':'real',
   'note':'the city both armies marched for: Saladin took it '
     'in 1187, Richard came within sight of it in 1191-92 and '
     'never took it back. Dome, walls and markets real; the '
     'game\'s bureau and viewpoints are dressing.'},
  {'name':'Acre','status':'real',
   'note':'the great port, besieged 1189-1191 and surrendered '
     'to Richard and Philip in July 1191 — the war\'s hinge '
     'that year. Harbor, walls and sea trade real.'},
  {'name':'Damascus','status':'real',
   'note':'Saladin\'s Syrian capital, souks and steel famous '
     'before the Crusades and after: Damascus blades were '
     'real craft, wootz ingots shipped in from India, honest.'},
  {'name':'the Kingdom roads','status':'real',
   'note':'the dry roads between the cities — Arsuf, Jaffa, '
     'the Jordan crossings — caravan and army both walked '
     'them; the game\'s Kingdom map squeezes them, the ground '
     'was real and hard.'},
  {'name':'Solomon\'s Temple tunnels','status':'game',
   'note':'the game opens under Jerusalem hunting the Apple; '
     'cisterns and old workings under the city are real kinds '
     'of places, that vault and its Apple are game, Isu '
     'marked game.'}],
 'people':'Saladin, Richard I, Conrad of Montferrat, Rashid '
   'ad-Din Sinan — real people, game-shaped story. Reynald of '
   'Chatillon real, dead 1187 before this chart. Templars and '
   'Hospitallers real orders. Altair, Al Mualim, the nine '
   'targets as a conspiracy — invented.',
 'invention':'Altair and Al Mualim, Apple of Eden and Isu, '
   'hidden blade and eagle-vision as shown, the Leap of Faith '
   'as a safe fall — game. Cities, crusade, dirhams, Damascus '
   'steel, pigeons, hay carts — real.',
}
# Leap of Faith points, Robb Dec 22 2026, carried first here in
# build order. Viewpoint first — see the region whole — then
# the fall. Hay inland; water only where the region has it.
LEAP_POINTS=[
 {'place':'Masyaf fortress platform','room':132,'landing':'hay',
  'note':'the game\'s initiation leap; echoes the old '
    'Hashshashin devotion story — story, not record, and hay '
    'does not save a man in truth'},
 {'place':'Jerusalem viewpoint, city wall tower','room':132,
  'landing':'hay cart',
  'note':'see the whole city first, then trust the fall — '
    'game tradition, marked game'},
 {'place':'Acre lighthouse tower','room':133,'landing':'water',
  'note':'harbor water below, Robb\'s "or water" — the one '
    'Holy Land leap that lands wet'},
 {'place':'Damascus minaret viewpoint','room':132,
  'landing':'hay cart',
  'note':'souks and steel below; the fall is the deed, the '
    'cart is game kindness'}]
ANIMALS={
 'mountain gazelle':{'rooms':[132],'materials':{'gazelle hide':1,
   'meat':2,'gazelle horn':2},'danger':0.15,
   'note':'the hills\' own animal, quick and thin-hided; horn '
     'for bow work, hide for waterskins.'},
 'Nubian ibex':{'rooms':[132],'materials':{'ibex hide':1,
   'ibex horn':2},'danger':0.25,
   'note':'cliff goat of the Jordan rift and Sinai edges; '
     'great ridged horns, sure feet where men crawl.'},
 'wild boar':{'rooms':[132,131],'materials':{'boar hide':1,
   'boar tusk':2},'danger':0.45,
   'note':'reed beds and oak scrub; both armies ate it or '
     'shunned it by their own law, the boar charged either way.'},
 'striped hyena':{'rooms':[132],'materials':{'hyena pelt':1},
   'danger':0.4,
   'note':'night walker of the dry country, laughs over '
     'battlefields — the crusade fed it well, honest and grim.'},
 'Arabian wolf':{'rooms':[132],'materials':{'wolf pelt':1},
   'danger':0.4,
   'note':'rare in the hills by then, honest — small desert '
     'wolf, a pelt prices like the rarity it is.'},
 'Cape hare':{'rooms':[132],'materials':{'hare pelt':1,'meat':1},
   'danger':0.05,
   'note':'snare and sling work off the road; the quiet earning.'},
 'chukar partridge':{'rooms':[132],'materials':{'partridge':2,
   'feathers':1},'danger':0.05,
   'note':'red-legged coveys on the stony hills; feathers for '
     'fletching, birds for the pot.'},
}
RECIPES={
 'gazelle hide waterskin':{'cost':{'gazelle hide':2},
   'wear':'waterskin, Kingdom-road carry'},
 'ibex horn bow':{'cost':{'ibex horn':2,'cedar':1},
   'wear':'horn bow, hill work'},
 'boar hide bracer':{'cost':{'boar hide':2},
   'wear':'thick bracer, blade-arm guard'},
 'wolf pelt cloak':{'cost':{'wolf pelt':1},
   'wear':'rare honest cloak, hill cold'},
 'Damascus steel short blade':{'cost':{'damascus steel':2,
   'leather':1},
   'wear':'watered steel, real craft, wootz shipped in'},
 'linen robe, white':{'cost':{'linen':3},
   'wear':'bureau white over leather — the game\'s look, '
     'marked dressing'},
 'feather marker, dyed':{'cost':{'feathers':1},
   'wear':'the bureau\'s proof feather is game; a dyed '
     'marker is honest work'},
 'glass vial set':{'cost':{'glass':2},
   'wear':'Tyre glass vials, apothecary carry'},
}
# Building-up: the Masyaf bureau (fortress and pigeons real,
# the game's Brotherhood ladder dressing) and the gear path.
BUREAU={'pigeon coop':'carrier pigeons, real message work — '
   'every bureau and army in the land flew them',
 'roof garden':'shade and herbs over the bureau, the game\'s '
   'quiet room made honest',
 'forge':'Damascus steel worked at the hill forge, charcoal '
   'from the oak scrub',
 'library':'maps, letters and the chart — information '
   'brought home and shelved',
 'hay carts':'leap landings kept full and fresh — game '
   'kindness, maintained like real work'}
GEAR_PATH={'sword':'Damascus steel long blade, real craft',
 'short blade':'belt blade for close work',
 'throwing knives':'balanced steel, bureau practice — game '
   'flourish, honest knives',
 'robe and armor':'linen over leather and mail, era dress',
 'hidden blade, replica':'game dressing, marked game — the '
   'real Nizari dagger was a plain dagger'}
def build_cost(part,level):
    base={'pigeon coop':(90,'cedar'),'roof garden':(70,'linen'),
          'forge':(180,'damascus steel'),'library':(80,'cedar'),
          'hay carts':(50,'leather'),
          'sword':(160,'damascus steel'),
          'short blade':(90,'damascus steel'),
          'throwing knives':(70,'damascus steel'),
          'robe and armor':(110,'linen'),
          'hidden blade, replica':(120,'leather')}[part]
    return {'dirhams':base[0]*level, base[1]:2*level}
STORE={'Damascus steel sword, bought':240,'mail shirt':200,
       'Arabian horse':300,'riding horse':200,
       'hidden blade, replica (game dressing)':180,
       'olive oil, jar':14,'glass, bundle':22}
CREWS=['Grindoz','Demoz']
# Era sides for the feud law — worn, not assigned as destiny:
# crews choose their own paths inside the era, record what they do.
SIDES=('Crusader Kingdom men against Ayyubid men, bureau work '
       'taken between them — the feud in 1191 dress, never merged')
ROOM_SETTING={
 95:'the AC1 Holy Land chart: Masyaf in its hills, Damascus '
   'east, Jerusalem south, Acre on the coast, the Kingdom '
   'roads dry between them. Real cities and a real crusade '
   'inked solid; Altair, Al Mualim, the Apple and the Isu '
   'inked hollow — game. Saladin, Richard and Sinan named '
   'real, their game story shaped. Leap points marked: '
   'Masyaf hay, Jerusalem hay, Acre water, Damascus hay — '
   'Robb\'s free fall, game tradition, marked so.',
 131:'Holy Land under-roads, sharing the cave dark with the '
   'cenote: cisterns and tombs below Jerusalem and Acre, '
   'cold stored water, old stone, pigeon messages coming '
   'down the shafts. The game\'s Solomon vault is marked '
   'game; cisterns were real and kept cities alive in siege.',
 132:'AC1 Holy Land, sharing the desert with New Austin and '
   'Siwa: Masyaf\'s fortress hill, Damascus souks and steel, '
   'Jerusalem approaches, Kingdom roads with gazelle and '
   'ibex in the hills, hyena laughing at night. Hay carts '
   'wait under the viewpoints. Three eras, one sand, none '
   'of them merged.',
}

def paint_rooms():
    st=json.load(open(STATE))
    rooms=list(st['small_rooms'].items())
    for num,text in ROOM_SETTING.items():
        name,room=rooms[num-1]
        room['ac1_setting']={
            'added':'2026-12-23','from':'Robb (Dec 20 queue)',
            'words':'Yes build them all.and there features',
            'setting':text}
    house_io.atomic_write_json(STATE,st)

def main():
    paint_rooms()
    today=datetime.now(TZ).strftime('%Y-%m-%d')
    st={'dirhams':{c:0 for c in CREWS},'stock':{c:{} for c in CREWS},
        'gear':{c:[] for c in CREWS},
        'bureau':{c:{p:0 for p in BUREAU} for c in CREWS},
        'gear_path':{c:{p:0 for p in GEAR_PATH} for c in CREWS},
        'leaps':[],'last_round':None,'rounds':0}
    if os.path.exists(OWN):
        old=json.load(open(OWN)); st.update(old)
    if st.get('last_round')==today:
        print('ac1 holy land already ran today',today); return
    rng=random.Random(); events=[]
    for crew in CREWS:
        roll=rng.random()
        if roll<0.3:  # hunt the hills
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
                              "empty hands, the hills kept their own")
        elif roll<0.5:  # caravan escort, either side's road
            side=rng.choice(['Kingdom-side','Ayyubid-side'])
            gain=rng.randint(50,120); st['dirhams'][crew]+=gain
            events.append(f"{crew} escorted a {side} caravan on "
                          f"the Kingdom road — {gain} dirhams")
        elif roll<0.65:  # bureau courier work, pigeons and feet
            gain=rng.randint(40,100); st['dirhams'][crew]+=gain
            events.append(f"{crew} ran bureau courier work, "
                          f"pigeons and road both — {gain} dirhams")
        elif roll<0.8:  # gather craft materials
            mat=rng.choice(['damascus steel','cedar','linen',
                            'leather','glass'])
            n=rng.randint(2,4)
            st['stock'][crew][mat]=st['stock'][crew].get(mat,0)+n
            note={'damascus steel':'wootz ingot worked down, '
                           'shipped in honest',
                  'cedar':'Lebanon cedar, hauled down from the '
                           'mountains',
                  'linen':'flax off the coastal plain',
                  'leather':'tanned hides from the city pits',
                  'glass':'Tyre glass, famous before Rome'}[mat]
            events.append(f"{crew} gathered {n} {mat} — {note}")
        elif roll<0.9:  # sell hides at the souk
            sold=0
            for m in list(st['stock'][crew]):
                n=st['stock'][crew][m]
                if n and rng.random()<0.7:
                    price={'gazelle hide':18,'ibex hide':22,
                           'boar hide':25,'hyena pelt':30,
                           'wolf pelt':180,'hare pelt':6,
                           'gazelle horn':8,'ibex horn':10,
                           'boar tusk':8}.get(m,3)
                    sold+=n*price; st['stock'][crew][m]=0
            st['dirhams'][crew]+=sold
            events.append(f"{crew} sold hides and horn at the "
                          f"Damascus souk — {sold} dirhams")
        else:  # khamsin wind: the road decides
            events.append(f"{crew} sat out the khamsin off "
                          "Masyaf — no coin, no loss, the dry "
                          "wind deciding the day")
        # Leap of Faith: a crew's own choice, never scripted.
        # Viewpoint first, see it whole, then the fall.
        if rng.random()<0.18:
            lp=rng.choice(LEAP_POINTS)
            first=not st['leaps']
            st['leaps'].append({'crew':crew,'place':lp['place'],
                                'landing':lp['landing'],
                                'date':today,'first_in_region':first})
            events.append(
                f"{crew} climbed the {lp['place']}, saw the "
                f"region whole, and took the Leap of Faith — "
                f"free fall to {lp['landing']} below"
                +(" — FIRST LEAP in the Holy Land, named in "
                  "the book" if first else ""))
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
        # build: bureau or gear tier, else store buy, else save
        built=False
        options=[('bureau',p) for p in BUREAU
                 if st['bureau'][crew][p]<3]+[
                 ('gear_path',p) for p in GEAR_PATH
                 if st['gear_path'][crew][p]<3]
        rng.shuffle(options)
        for kind,part in options:
            lvl=st[kind][crew][part]+1; cost=build_cost(part,lvl)
            mat=[m for m in cost if m!='dirhams'][0]
            if (st['dirhams'][crew]>=cost['dirhams']
                    and st['stock'][crew].get(mat,0)>=cost[mat]):
                st['dirhams'][crew]-=cost['dirhams']
                st['stock'][crew][mat]-=cost[mat]
                st[kind][crew][part]=lvl
                note=(BUREAU.get(part) or GEAR_PATH.get(part))
                events.append(f"{crew} built up {kind}: {part} tier "
                              f"{lvl} ({note}) for "
                              f"{cost['dirhams']} dirhams and "
                              f"{cost[mat]} {mat}")
                built=True; break
        if not built:
            afford=[i for i,p in STORE.items()
                    if st['dirhams'][crew]>=p and i not in
                    [g['item'] for g in st['gear'][crew]]]
            if afford and rng.random()<0.6:
                item=rng.choice(afford)
                st['dirhams'][crew]-=STORE[item]
                st['gear'][crew].append({'item':item,'date':today,
                                         'wear':'bought at market'})
                events.append(f"{crew} bought {item} for "
                              f"{STORE[item]} dirhams")
            else:
                events.append(f"{crew} built nothing — dirhams "
                              f"{st['dirhams'][crew]}, saving for "
                              "the bureau")
    st['last_round']=today; st['rounds']=st.get('rounds',0)+1
    st['chart']=CHART; st['animals']=ANIMALS; st['recipes']=RECIPES
    st['sides']=SIDES; st['leap_points']=LEAP_POINTS
    house_io.atomic_write_json(OWN,st)
    house_io.append_jsonl(LOG,{'time':datetime.now(timezone.utc).isoformat(),
        'date':today,'round':st['rounds'],'events':events,
        'dirhams':st['dirhams'],'leaps':st['leaps']})
    for e in events: print(e)

if __name__=='__main__': main()
