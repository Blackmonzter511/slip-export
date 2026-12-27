#!/usr/bin/env python3
"""valhalla_chart.py — Robb, Dec 20 2026 evening: "And then use ac
vahalla to build the same thing from that map layout etc etc etc"

Same treatment as the Black Flag sea, from the Assassin's Creed
Valhalla map: Norway fjords, Ravensthorpe, the English kingdoms,
rivers, monasteries and raids, hunting and fishing, crafting and
gear, settlement building-up, silver economy, longship upgrades.
Painted into the land rooms — the water chart rooms stay Black
Flag's. Honesty kept the way the evening's check kept it: kingdoms,
rivers, raids and silver are real; Eivor is invented, Ravensthorpe
is game (the real Great Heathen Army wintered at Repton), gods as
Isu reincarnations are game, polar-bear and stag mounts are shop
skins — Vikings rode horses and sailed longships. Earned, not
free: silver, materials and upgrades come from raids, trade,
hunting and fishing, or not at all. One round a day on Robb's
date; second run gates. Sequential tick. Own state/log.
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
OWN=os.path.join(HERE,'state','valhalla-chart-state.json')
LOG=os.path.join(HERE,'state','valhalla-chart-log.jsonl')

CHART={
 'places':[
  {'name':'Norway fjords (Rygjafylke / Stavanger shape)','status':'real',
   'note':'steep fjords, small kingdoms, Harald Fairhair gathering '
     'Norway c.872 — the push that sent many sailing. Game start.'},
  {'name':'Ravensthorpe, Mercia','status':'game',
   'note':'Eivor\'s settlement is invented. The real Great Heathen '
     'Army wintered at Repton 873-874, in Mercia on the Trent.'},
  {'name':'Mercia','status':'real','note':'midland kingdom, '
     'Tamworth and Repton, fought over by Danes and Saxons.'},
  {'name':'East Anglia','status':'real','note':'flat fen and river '
     'country, King Edmund killed by the Danes 869.'},
  {'name':'Northumbria / Jorvik (York)','status':'real',
   'note':'York taken 866, Danish Jorvik after; Bloodaxe later.'},
  {'name':'Wessex / Winchester','status':'real','note':'Alfred\'s '
     'kingdom, the one that held; Edington 878.'},
  {'name':'Lunden (London)','status':'real','note':'Roman walls, '
     'trade port, Danes wintered there 871-872.'},
  {'name':'monasteries (Lindisfarne shape)','status':'real',
   'note':'rich, coastal, undefended — Lindisfarne 793 opened the '
     'Viking Age in English memory. Raids for silver and supplies '
     'are real; the game\'s supply counters are game.'}],
 'rivers':['Trent — Repton and the winter camp','Thames — Lunden '
   'and the road into Wessex','Ouse — Jorvik','Severn — Mercia\'s '
   'west door','rivers are roads: longships row where armies march'],
 'invention':'Eivor, Ravensthorpe, gods as Isu reincarnated '
   '(Odin in Eivor, Tyr in Sigurd, Loki in Basim), polar-bear and '
   'stag mounts, one warrior taking kingdoms — game. Kingdoms, '
   'rivers, raids, silver, longships — real.',
}
ANIMALS={
 'red deer':{'rooms':[135,129],'materials':{'leather':2,'antler':1},'danger':0.15,
   'note':'forest edge and meadow; leather is the gear workhorse.'},
 'wild boar':{'rooms':[135],'materials':{'leather':1,'boar tusk':2},'danger':0.45,
   'note':'charges when cornered; tusks for trim, hide tough.'},
 'grey wolf':{'rooms':[135,130],'materials':{'wolf pelt':1,'wolf teeth':2},'danger':0.5,
   'note':'pack country; hunted for pelt, respected for teeth.'},
 'brown bear':{'rooms':[130,135],'materials':{'bear pelt':1,'bear claws':2},'danger':0.7,
   'note':'mountain and deep forest; a bear pelt is a captain\'s '
     'cloak in the north. Berserker shape, honestly dangerous.'},
 'river fish (salmon/trout)':{'rooms':[135,129],'materials':{'fish':2},'danger':0.05,
   'note':'line and spear in the rivers; food and trade, the '
     'quiet earning.'},
 'arctic fox':{'rooms':[130],'materials':{'fox pelt':1},'danger':0.2,
   'note':'snow country pelt, white trim for headwear.'},
}
RECIPES={
 'leather armor':{'cost':{'leather':3},'wear':'crew armor, standard'},
 'bear pelt cloak':{'cost':{'bear pelt':1},'wear':'captain cloak, north rank'},
 'wolf pelt hood':{'cost':{'wolf pelt':1},'wear':'fitted headwear, pack hood'},
 'fox trim cap':{'cost':{'fox pelt':1},'wear':'headwear trim, white'},
 'boar tusk pendant':{'cost':{'boar tusk':1},'wear':'crew pendant'},
 'antler comb':{'cost':{'antler':1},'wear':'carved comb, trade goods'},
 'iron seax':{'cost':{'iron':2},'wear':'belt knife, every free hand'},
 'iron axe head':{'cost':{'iron':3},'wear':'war axe, forge work'},
 'silver arm ring':{'cost':{'silver ingot':1},'wear':'oath ring, rank shown'},
}
# Settlement building-up (Ravensthorpe path, marked game) and
# longship upgrades: tiers cost silver + raw materials from raids.
SETTLEMENT={'longhouse':'the hall, feasts and law','forge':'iron work, gear mended',
 'barracks':'more spears housed','stable':'horses — real mounts, not bears',
 'shipyard':'longships built and mended','trading post':'silver moves here'}
LONGSHIP={'hull':'oak strakes, shallow draft','sail':'wool sail, red stripes',
 'shields':'shield row along the rail','dragon head':'carved prow, fear first'}
def build_cost(part,level):
    base={'longhouse':(200,'timber'),'forge':(150,'iron'),
          'barracks':(120,'timber'),'stable':(100,'timber'),
          'shipyard':(180,'timber'),'trading post':(90,'timber'),
          'hull':(160,'timber'),'sail':(80,'cloth'),
          'shields':(60,'timber'),'dragon head':(70,'timber')}[part]
    return {'silver':base[0]*level, base[1]:2*level}
STORE={'common seax':50,'war axe':140,'round shield':90,
       'bow and arrows':110,'silver arm ring, bought':200}
CREWS=['Grindoz','Demoz']
ROOM_SETTING={
 95:'the old stories room keeps the Valhalla chart: Norway '
   'fjords at the top, the sea road down to England, Mercia, '
   'East Anglia, Northumbria and Wessex inked solid because '
   'they are real, Ravensthorpe inked hollow because it is '
   'game — the real army wintered at Repton. Monasteries '
   'marked along the coasts and rivers, Lindisfarne shape. '
   'Isu gods and bear mounts marked game in the margin.',
 129:'grassland England: Mercian fields and river meadows, '
   'the settlement rising in the middle — longhouse, forge, '
   'barracks, stable, shipyard, trading post, built tier by '
   'tier from raid silver and timber. Deer at the field edge, '
   'fish in the river, Saxon burhs on the horizon.',
 130:'snowy mountain Norway: fjord walls, pine and rock, '
   'brown bears and wolves in the high forest, arctic fox on '
   'the snow. The home the ships sail from; nobody rides a '
   'polar bear here, whatever the shop sells.',
 135:'forest hunting ground: red deer, boar in the oak mast, '
   'wolves at dusk, bear sign on the pines, salmon in the '
   'river running through. Leather, pelt, tusk and antler '
   'country — gear is made from what the forest gives.',
}

def paint_rooms():
    st=json.load(open(STATE))
    rooms=list(st['small_rooms'].items())
    for num,text in ROOM_SETTING.items():
        name,room=rooms[num-1]
        room['valhalla_setting']={
            'added':'2026-12-20','from':'Robb',
            'words':'And then use ac vahalla to build the same '
                    'thing from that map layout etc etc etc',
            'setting':text}
    house_io.atomic_write_json(STATE,st)

def main():
    paint_rooms()
    today=datetime.now(TZ).strftime('%Y-%m-%d')
    st={'silver':{c:0 for c in CREWS},'stock':{c:{} for c in CREWS},
        'gear':{c:[] for c in CREWS},
        'settlement':{c:{p:0 for p in SETTLEMENT} for c in CREWS},
        'longship':{c:{p:0 for p in LONGSHIP} for c in CREWS},
        'last_round':None,'rounds':0}
    if os.path.exists(OWN):
        old=json.load(open(OWN)); st.update(old)
    if st.get('last_round')==today:
        print('valhalla already ran today',today); return
    rng=random.Random(); events=[]
    for crew in CREWS:
        roll=rng.random()
        if roll<0.35:  # monastery / river raid
            gain=rng.randint(50,150)
            st['silver'][crew]+=gain
            for mat in rng.sample(['timber','iron','cloth','silver ingot'],2):
                n=rng.randint(1,3)
                st['stock'][crew][mat]=st['stock'][crew].get(mat,0)+n
            events.append(f"{crew} raided a river monastery — silver "
                          f"and supplies taken, {gain} silver, "
                          "raw materials in the hold")
        elif roll<0.6:  # hunt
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
                              "empty hands, the forest kept its own")
        elif roll<0.8:  # trade / fishing silver
            gain=rng.randint(25,70); st['silver'][crew]+=gain
            events.append(f"{crew} traded at the post and fished the "
                          f"river — {gain} silver earned")
        else:  # timber / iron gathering
            mat=rng.choice(['timber','iron','cloth']); n=rng.randint(2,4)
            st['stock'][crew][mat]=st['stock'][crew].get(mat,0)+n
            events.append(f"{crew} gathered {n} {mat} — building stock")
        # craft one gear piece if stock allows
        afford=[r for r,i in RECIPES.items()
                if all(st['stock'][crew].get(m,0)>=n
                       for m,n in i['cost'].items())]
        if afford and rng.random()<0.7:
            r=rng.choice(afford)
            for m,n in RECIPES[r]['cost'].items(): st['stock'][crew][m]-=n
            st['gear'][crew].append({'item':r,'date':today,
                                     'wear':RECIPES[r]['wear']})
            events.append(f"{crew} crafted {r} ({RECIPES[r]['wear']})")
        # build: settlement or longship tier, else store buy, else save
        built=False
        options=[('settlement',p) for p in SETTLEMENT
                 if st['settlement'][crew][p]<3]+[
                 ('longship',p) for p in LONGSHIP
                 if st['longship'][crew][p]<3]
        rng.shuffle(options)
        for kind,part in options:
            lvl=st[kind][crew][part]+1; cost=build_cost(part,lvl)
            mat=[m for m in cost if m!='silver'][0]
            if (st['silver'][crew]>=cost['silver']
                    and st['stock'][crew].get(mat,0)>=cost[mat]):
                st['silver'][crew]-=cost['silver']
                st['stock'][crew][mat]-=cost[mat]
                st[kind][crew][part]=lvl
                note=(SETTLEMENT.get(part) or LONGSHIP.get(part))
                events.append(f"{crew} built up {kind}: {part} tier "
                              f"{lvl} ({note}) for {cost['silver']} "
                              f"silver and {cost[mat]} {mat}")
                built=True; break
        if not built:
            afford=[i for i,p in STORE.items()
                    if st['silver'][crew]>=p and i not in
                    [g['item'] for g in st['gear'][crew]]]
            if afford and rng.random()<0.6:
                item=rng.choice(afford)
                st['silver'][crew]-=STORE[item]
                st['gear'][crew].append({'item':item,'date':today,
                                         'wear':'bought at the post'})
                events.append(f"{crew} bought {item} for "
                              f"{STORE[item]} silver")
            else:
                events.append(f"{crew} built nothing — silver "
                              f"{st['silver'][crew]}, saving for "
                              "the settlement")
    st['last_round']=today; st['rounds']=st.get('rounds',0)+1
    st['chart']=CHART; st['animals']=ANIMALS; st['recipes']=RECIPES
    house_io.atomic_write_json(OWN,st)
    house_io.append_jsonl(LOG,{'time':datetime.now(timezone.utc).isoformat(),
        'date':today,'round':st['rounds'],'events':events,
        'silver':st['silver']})
    for e in events: print(e)

if __name__=='__main__': main()
