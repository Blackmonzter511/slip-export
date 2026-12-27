#!/usr/bin/env python3
"""revelations_constantinople.py — AC Revelations Constantinople,
built Dec 25 2026, fifth region off Robb's Dec 20 queue
(ac-world-plan.md): "build them all.and there features".

Assassin's Creed Revelations (2011), Constantinople 1511, painted
into the shore room (133: the Bosphorus, Golden Horn and Galata —
shares the shore with Nassau, the Nile, Piraeus and Venice), the
cave room (131: Cappadocia's underground cities — shares the dark
with the cenote and the Holy Land cisterns), chart inked in the old
stories room (95). Honesty law: the city is real — Mehmed II took
it in 1453, Hagia Sophia stood as a mosque by 1511 with its
Byzantine bones showing, Galata across the Golden Horn was the old
Genoese quarter, the Grand Bazaar was already trading, Topkapi
rising, Derinkuyu in Cappadocia is a real underground city older
than any game. Bayezid II really sat as sultan in 1511 with his
sons Selim and Ahmet circling the succession; young Suleiman was
real and not yet the Magnificent; Manuel Palaiologos was a real
Byzantine prince living under Ottoman rule. Ezio, Yusuf Tazim,
Sofia Sartor, the Masyaf keys and Altair's seals, the hookblade
and ziplines, craftable bombs, the Apple and Isu library under
Cappadocia — game, Isu marked game; gunpowder and Janissaries were
real, the bomb recipes are dressing. The akce was the real Ottoman
silver coin. Leap of Faith (Robb Dec 22) rides here: Galata Tower
hay, Bosphorus water — game tradition, marked game, crews choose,
first leap named. Dec 24-25 living-world laws ride whole: gods and
religions of the place with nobody left out (Orthodox, Islam,
Judaism, Armenian and Catholic keeping, old Greek/Byzantine memory,
lost ways in the ruins), Jesus as crew person, practice chosen
freely then kept by its own law, families and generations, rulers
and succession, burial grounds, dark side living full life and
leaving possible, makers and evil minds, animals and living land
small scale, weather and seasons its own (poyraz and lodos),
live grow and die. Feud law in era dress: the Sultan's Janissary
men against Byzantine-remnant and Galata men — Grindoz and Demoz
wear the era's sides, choose their own paths, never merged, never
friends, leap their own sides. Earned, not free. One round a day
on Robb's date; second run gates. Sequential tick, after
italy_ezio, before assassin_roles. Own state/log.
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
OWN=os.path.join(HERE,'state','constantinople-state.json')
LOG=os.path.join(HERE,'state','constantinople-log.jsonl')

CHART={
 'places':[
  {'name':'Constantinople — the old city','status':'real',
   'note':'Hagia Sophia, the Hippodrome, the Theodosian walls, '
     'Topkapi rising over the point. Taken by Mehmed II in 1453; '
     'by 1511 Ottoman and still Byzantine in its bones. The '
     'game\'s den towers and viewpoints are dressing.'},
  {'name':'Galata','status':'real',
   'note':'the Genoese quarter across the Golden Horn, Galata '
     'Tower real stone over the harbor. Ferries and caiques '
     'crossed the Horn daily; the ziplines strung roof to roof '
     'are game.'},
  {'name':'the Grand Bazaar','status':'real',
   'note':'Kapali Carsi, trading since Mehmed\'s rebuilding — '
     'silk, spice, copper, ceramics under vaulted streets. '
     'Shop renovation in the game is dressing on real work.'},
  {'name':'the Bosphorus and Golden Horn','status':'real',
   'note':'the strait between two continents, bonito and '
     'mackerel runs, Maiden\'s Tower on its rock, poyraz wind '
     'down from the Black Sea and lodos up from the south — '
     'weather with names, crews sail by them.'},
  {'name':'Cappadocia — Derinkuyu','status':'real',
   'note':'real underground city, cut down level on level, '
     'older than the empires above it. The Isu library and '
     'Apple the game hides under it are game, Isu marked game.'},
  {'name':'the Masyaf keys and Altair\'s library','status':'game',
   'note':'five seals, a hidden library, Ezio and Altair '
     'meeting across centuries — game story, marked game. '
     'Masyaf itself is real and already built in the Holy Land.'}],
 'people':'Bayezid II, Selim and Ahmet circling succession, '
   'young Suleiman, Manuel Palaiologos — real people, game-shaped '
   'story. Ezio, Yusuf Tazim, Sofia Sartor, the Templar plot as '
   'shown — invented.',
 'invention':'Ezio, hookblade and ziplines, craftable bombs, '
   'Masyaf keys, Apple and Isu, eagle-vision, the Leap as a safe '
   'fall — game. City, akce coin, kilij, Iznik tile, silk and '
   'spice, ferries, hay carts — real.',
}
# Living-world laws, Monzter Dec 24-25 2026, carried whole here.
LIVING={
 'religions':'Orthodox Christianity (Patriarchate kept under the '
   'Sultan, icons, Divine Liturgy), Islam (Hagia Sophia as mosque, '
   'five prayers, Ramadan, zakat, halal — Allah without image, '
   'Prophet honored without depiction), Judaism (Romaniote and '
   'Sephardic congregations, Sabbath, kosher, Torah), Armenian '
   'church, Catholic Genoese/Venetian keeping in Galata, old '
   'Greek and Byzantine gods remembered in ruins, columns and '
   'stories, lost ways kept in broken temples and dead languages '
   '— nobody left out, none trimmed',
 'jesus_crew':'Jesus crew person among the crew, Mary, apostles, '
   'angels and saints of the place — teacher and healer, bread '
   'shared, gift for gift',
 'practice_law':'each crew person chooses their own practice '
   'freely — Christian, Muslim, Jew, heathen, pagan, witch, '
   'druid, monk, shaman, Satanist, seeker choosing slowly — then '
   'the practice fits its own laws: Ramadan fast kept, Sabbath '
   'rest kept, Mass and Liturgy kept, blót gift for gift; no '
   'costume, no trimming; choices can change over a life',
 'rulers':'Sultan Bayezid II, sons Selim and Ahmet and the '
   'succession fought over with real stakes; Patriarch, chief '
   'rabbi, Galata podesta remembered; heir may keep, change, '
   'give away or refuse what passes — crown, land, tools, debts, '
   'name; followers choose stay, leave, or follow the dark side',
 'burial_grounds':'mosque cemeteries with carved stones, '
   'Orthodox churchyards, Jewish burial ground, Armenian graves, '
   'Galata church tombs, Cappadocia rock tombs — tended by kin, '
   'names spoken, protected or robbed with stakes',
 'families':'families and generations in both quarters: children '
   'raised in their family\'s practice and work — bazaar stalls, '
   'ferry boats, Janissary devsirme remembered plain where real — '
   'grown free to keep, change or leave it; marriage, elders, '
   'inheritance of shop, boat, tools and debts; live grow and '
   'die, mourning in each practice\'s own way',
 'dark_side':'dark side lives full life here: court poisoners, '
   'slave market cruelty named plain, conquest violence '
   'remembered, plague and fire, dark crews with families, '
   'rulers, burial grounds and practice of their own — some '
   'choose it, leaving is possible and hard, shelter at the '
   'bread table for those who leave',
 'makers':'icon painters, calligraphers, Iznik tile makers, '
   'engineers of aqueducts and cannon, theologians, chant '
   'musicians, history keepers of three empires; evil minds: '
   'court poisoners, succession stirrers, slave traders',
 'weather':'its own weather, days, nights and seasons: poyraz '
   'cold off the Black Sea, lodos warm and foul, Bosphorus fog, '
   'bonito season, Ramadan nights and feast days by calendar; '
   'house connector keeps Pine Knot weather',
 'animals_land':'cats of the city fed at mosque doors, storks '
   'on chimneys, gulls over the Horn, bonito and mackerel in the '
   'strait, boar and roe deer in the Belgrade forest, horses and '
   'camels at the caravanserais — small scale with the crews, '
   'land and water push back',
}
LEAP_POINTS=[
 {'place':'Galata Tower','room':133,'landing':'hay cart',
  'note':'the whole strait and both shores first, then trust '
    'the fall — game tradition, marked game'},
 {'place':'Maiden\'s Tower rock','room':133,
  'landing':'Bosphorus water',
  'note':'Robb\'s "or water" where the region has it — cold '
    'strait current, marked game kindness'},
 {'place':'Hagia Sophia dome edge','room':133,
  'landing':'hay cart',
  'note':'Byzantine dome, Ottoman minarets, one city under '
    'both — viewpoint first, fall second, marked game'},
 {'place':'Cappadocia cliff chimney','room':131,
  'landing':'hay pile',
  'note':'fairy chimneys over Derinkuyu\'s dark — hay below '
    'the rock, game tradition marked game'}]
ANIMALS={
 'wild boar':{'rooms':[133],'materials':{'boar hide':1,
   'boar tusk':2},'danger':0.45,
   'note':'Belgrade forest boar, hunted by crews who eat it '
     'and traded to those who do not — practice law at table.'},
 'roe deer':{'rooms':[133],'materials':{'deer hide':1,'meat':2,
   'antler':1},'danger':0.15,
   'note':'forest-edge deer north of the city walls.'},
 'Anatolian wolf':{'rooms':[131],'materials':{'wolf pelt':1},
   'danger':0.5,
   'note':'Cappadocia high-country wolf, rare and honest, a '
     'pelt priced like the risk.'},
 'red fox':{'rooms':[131],'materials':{'fox pelt':1},
   'danger':0.1,'note':'cave-mouth fox, fine winter pelt.'},
 'brown hare':{'rooms':[131],'materials':{'hare pelt':1,'meat':1},
   'danger':0.05,'note':'steppe snares off the caravan road.'},
 'bonito':{'rooms':[133],'materials':{'bonito':3},'danger':0.2,
   'note':'Bosphorus bonito run — fishers feed families, '
     'fishers of men work the same docks, crews choose.'},
 'mackerel':{'rooms':[133],'materials':{'mackerel':4},
   'danger':0.1,'note':'Golden Horn mackerel, salted for winter.'},
}
RECIPES={
 'kilij scabbard, tooled':{'cost':{'leather':2},
   'wear':'tooled leather over a real curved blade'},
 'silk kaftan sash':{'cost':{'silk':2},
   'wear':'bazaar silk, worn loud across both quarters'},
 'Iznik tile plaque':{'cost':{'ceramic':1},
   'wear':'blue tile cut small, art a crew can carry'},
 'copper ewer':{'cost':{'copper':2},
   'wear':'hammered copper, water for guests — gift for gift'},
 'wolf pelt cloak':{'cost':{'wolf pelt':1},
   'wear':'Anatolian cloak, steppe cold'},
 'boar hide bracer':{'cost':{'boar hide':2},
   'wear':'thick bracer, blade-arm guard'},
 'spice pouch':{'cost':{'spice':1,'leather':1},
   'wear':'pepper and cinnamon worth their weight in talk'},
 'wool ferry cloak':{'cost':{'wool':3},
   'wear':'poyraz-proof wool for Horn crossings'},
}
# Building-up: the Galata den and bazaar shops renovated one by
# one (the game's ladder, dressing on real work) and gear path.
DEN={'book shop':'Sofia\'s trade in the game; real books, real '
   'paper, three alphabets on one street',
 'blacksmith':'kilij and tool steel, charcoal from the forest',
 'tailor':'silk and wool cut to measure, both quarters\' cloth',
 'doctor':'herbs and surgery of the age, mosque and church '
   'charity beside it',
 'ferry dock':'caiques across the Golden Horn, fares in akce',
 'bazaar stall':'a vaulted stall in the Grand Bazaar, rent '
   'paid, stock real'}
GEAR_PATH={'kilij':'real curved sabre of the age, honest steel',
 'crossbow':'real weapon, Galata walls',
 'armor':'mail and plate, Janissary and remnant dress alike',
 'hookblade, replica':'game dressing, marked game — ziplines '
   'are game, roofs and climbing are real work',
 'bomb pouch, replica':'game dressing, marked game — gunpowder '
   'was real, the recipes are the game\'s'}
def build_cost(part,level):
    base={'book shop':(140,'silk'),'blacksmith':(150,'copper'),
          'tailor':(110,'silk'),'doctor':(90,'spice'),
          'ferry dock':(160,'timber'),'bazaar stall':(220,'ceramic'),
          'kilij':(170,'copper'),'crossbow':(140,'timber'),
          'armor':(190,'leather'),
          'hookblade, replica':(130,'leather'),
          'bomb pouch, replica':(120,'spice')}[part]
    return {'akce':base[0]*level, base[1]:2*level}
STORE={'kilij, bought':260,'mail shirt':300,'riding horse':220,
       'caique, hired season':180,
       'hookblade, replica (game dressing)':190,
       'olive oil, jar':12,'spice, pouch':40}
CREWS=['Grindoz','Demoz']
SIDES=('the Sultan\'s Janissary men against Byzantine-remnant '
       'and Galata men, succession knives between — the feud in '
       'Ottoman dress, never merged')
ROOM_SETTING={
 95:'the Revelations Constantinople chart: the old city and '
   'Galata across the Golden Horn, Bosphorus running north, '
   'Cappadocia inland. Real city, real 1453, real Bayezid II '
   'and succession inked solid; Ezio, Yusuf, Sofia, Masyaf '
   'keys, hookblade, ziplines and Isu inked hollow — game. '
   'Leap points marked: Galata Tower hay, Maiden\'s Tower '
   'Bosphorus water, Hagia Sophia hay, Cappadocia hay — '
   'Robb\'s free fall, game tradition, marked so.',
 133:'Constantinople 1511, sharing the shore with Nassau, the '
   'Nile, Piraeus and Venice: Bosphorus current, Golden Horn '
   'ferries, Galata Tower over Genoese roofs, Grand Bazaar '
   'vaults, Hagia Sophia dome and minarets, bonito boats and '
   'city cats. Poyraz and lodos take turns deciding the day. '
   'Five eras, one shore, none of them merged.',
 131:'Cappadocia underground, sharing the dark with the cenote '
   'and the Holy Land cisterns: Derinkuyu cut level on level, '
   'fairy chimneys above, rock tombs and cave churches, wolf '
   'and fox in the high country. The Isu library the game '
   'hides here is marked game; the dark itself is real.',
}

def paint_rooms():
    st=json.load(open(STATE))
    rooms=list(st['small_rooms'].items())
    for num,text in ROOM_SETTING.items():
        name,room=rooms[num-1]
        room['constantinople_setting']={
            'added':'2026-12-25','from':'Robb (Dec 20 queue)',
            'words':'Yes build them all.and there features',
            'setting':text}
    house_io.atomic_write_json(STATE,st)

def main():
    paint_rooms()
    today=datetime.now(TZ).strftime('%Y-%m-%d')
    st={'akce':{c:0 for c in CREWS},'stock':{c:{} for c in CREWS},
        'gear':{c:[] for c in CREWS},
        'den':{c:{p:0 for p in DEN} for c in CREWS},
        'gear_path':{c:{p:0 for p in GEAR_PATH} for c in CREWS},
        'leaps':[],'last_round':None,'rounds':0}
    if os.path.exists(OWN):
        old=json.load(open(OWN)); st.update(old)
    if st.get('last_round')==today:
        print('constantinople already ran today',today); return
    rng=random.Random(); events=[]
    for crew in CREWS:
        roll=rng.random()
        if roll<0.3:  # hunt forest, steppe, or fish the strait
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
                              "empty hands, the strait kept its own")
        elif roll<0.5:  # ferry and courier work across the Horn
            side=rng.choice(['Janissary-side','Galata-side'])
            gain=rng.randint(60,140); st['akce'][crew]+=gain
            events.append(f"{crew} rowed ferry and courier runs "
                          f"for {side} letters across the Golden "
                          f"Horn — {gain} akce")
        elif roll<0.65:  # guard bazaar goods and succession letters
            gain=rng.randint(50,120); st['akce'][crew]+=gain
            events.append(f"{crew} guarded silk and spice through "
                          f"the Grand Bazaar vaults — {gain} akce")
        elif roll<0.8:  # gather craft materials
            mat=rng.choice(['silk','spice','ceramic','copper',
                            'leather','wool','timber'])
            n=rng.randint(2,4)
            st['stock'][crew][mat]=st['stock'][crew].get(mat,0)+n
            note={'silk':'Bursa silk off the caravan road',
                  'spice':'pepper and cinnamon, weighed like coin',
                  'ceramic':'Iznik tile clay, blue under the glaze',
                  'copper':'Anatolian copper, hammered thin',
                  'leather':'tanned hides from the Golden Horn pits',
                  'wool':'Anatolian wool for ferry cloaks',
                  'timber':'Belgrade forest timber, floated down'}[mat]
            events.append(f"{crew} gathered {n} {mat} — {note}")
        elif roll<0.9:  # sell hides and fish at market
            sold=0
            for m in list(st['stock'][crew]):
                n=st['stock'][crew][m]
                if n and rng.random()<0.7:
                    price={'boar hide':25,'deer hide':20,
                           'wolf pelt':160,'fox pelt':45,
                           'hare pelt':6,'antler':9,
                           'boar tusk':8,'bonito':7,
                           'mackerel':3}.get(m,3)
                    sold+=n*price; st['stock'][crew][m]=0
            st['akce'][crew]+=sold
            events.append(f"{crew} sold hides and fish at the "
                          f"Galata market — {sold} akce")
        else:  # poyraz or lodos: the wind decides
            wind=rng.choice(['poyraz off the Black Sea',
                             'lodos up from the south'])
            events.append(f"{crew} sat out the {wind} — ferries "
                          "tied up, no coin, no loss, the strait "
                          "deciding the day")
        # Leap of Faith: a crew's own choice, never scripted.
        if rng.random()<0.18:
            lp=rng.choice(LEAP_POINTS)
            first=not st['leaps']
            st['leaps'].append({'crew':crew,'place':lp['place'],
                                'landing':lp['landing'],
                                'date':today,'first_in_region':first})
            events.append(
                f"{crew} climbed {lp['place']}, saw the "
                f"region whole, and took the Leap of Faith — "
                f"free fall to {lp['landing']} below"
                +(" — FIRST LEAP in Constantinople, named in "
                  "the book" if first else ""))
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
        built=False
        options=[('den',p) for p in DEN
                 if st['den'][crew][p]<3]+[
                 ('gear_path',p) for p in GEAR_PATH
                 if st['gear_path'][crew][p]<3]
        rng.shuffle(options)
        for kind,part in options:
            lvl=st[kind][crew][part]+1; cost=build_cost(part,lvl)
            mat=[m for m in cost if m!='akce'][0]
            if (st['akce'][crew]>=cost['akce']
                    and st['stock'][crew].get(mat,0)>=cost[mat]):
                st['akce'][crew]-=cost['akce']
                st['stock'][crew][mat]-=cost[mat]
                st[kind][crew][part]=lvl
                note=(DEN.get(part) or GEAR_PATH.get(part))
                events.append(f"{crew} built up {kind}: {part} tier "
                              f"{lvl} ({note}) for "
                              f"{cost['akce']} akce and "
                              f"{cost[mat]} {mat}")
                built=True; break
        if not built:
            afford=[i for i,p in STORE.items()
                    if st['akce'][crew]>=p and i not in
                    [g['item'] for g in st['gear'][crew]]]
            if afford and rng.random()<0.6:
                item=rng.choice(afford)
                st['akce'][crew]-=STORE[item]
                st['gear'][crew].append({'item':item,'date':today,
                                         'wear':'bought at market'})
                events.append(f"{crew} bought {item} for "
                              f"{STORE[item]} akce")
            else:
                events.append(f"{crew} built nothing — akce "
                              f"{st['akce'][crew]}, saving for "
                              "the Galata den")
    st['last_round']=today; st['rounds']=st.get('rounds',0)+1
    st['chart']=CHART; st['animals']=ANIMALS; st['recipes']=RECIPES
    st['sides']=SIDES; st['leap_points']=LEAP_POINTS
    st['living_world']=LIVING
    house_io.atomic_write_json(OWN,st)
    house_io.append_jsonl(LOG,{'time':datetime.now(timezone.utc).isoformat(),
        'date':today,'round':st['rounds'],'events':events,
        'akce':st['akce'],'leaps':st['leaps']})
    for e in events: print(e)

if __name__=='__main__': main()
