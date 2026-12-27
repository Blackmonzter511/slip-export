#!/usr/bin/env python3
"""rdr2_world.py — Robb, Dec 20 2026 evening: "And I got another
to add the old west days RDR2 and all its things"

Red Dead Redemption 2's 1899 old west joined to the connected
world, same treatment: chart, hunting/fishing, crafting, camp
building-up, economy, honest real vs game. The states are
fictional, modeled on real ground: New Hanover (plains/Heartlands,
Valentine a livestock town), Lemoyne (bayou and Saint Denis, New
Orleans shape), Ambarino (snowy Grizzlies, Rockies shape), New
Austin (desert, Blackwater/Armadillo, Texas/New Mexico shape),
West Elizabeth (Tall Trees forest). Arthur Morgan and the Van der
Linde gang are invented; the dying outlaw age, railroads closing
the frontier, Pinkerton shape, honor and bounties as systems are
game dressing on a real end of an era. Horses are real transport
and real partners — bonding, feeding, brushing, no bear mounts
needed. Earned, not free: dollars, pelts and camp upgrades from
hunting, fishing, work and bounties; honor moves by choices;
bounty on your head if you rob. One round a day on Robb's date;
second run gates. Sequential tick. Own state/log.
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
OWN=os.path.join(HERE,'state','rdr2-world-state.json')
LOG=os.path.join(HERE,'state','rdr2-world-log.jsonl')

CHART={
 'states':[
  {'name':'New Hanover — Heartlands, Valentine','status':'mixed',
   'note':'fictional state on real plains ground; Valentine a '
     'livestock and rail town, mud, saloons, cattle money.'},
  {'name':'Lemoyne — Saint Denis, bayou','status':'mixed',
   'note':'Saint Denis is New Orleans in shape and spirit; '
     'bayou, gators, old money, law with long memory.'},
  {'name':'Ambarino — the Grizzlies','status':'mixed',
   'note':'snowy Rockies shape; Colter a mining ghost town; '
     'weather kills the careless.'},
  {'name':'New Austin — Blackwater, Armadillo','status':'mixed',
   'note':'desert Texas/New Mexico shape; Blackwater is where '
     'the ferry job went wrong, game story on real ground.'},
  {'name':'West Elizabeth — Tall Trees','status':'mixed',
   'note':'redwood-dark forest, bears and old grudges.'}],
 'systems':'honor (choices move it, world answers), bounties '
   '(rob and the law prices your head), camp building (tents, '
   'wagons, provisions, morale), horses (bond, feed, brush, '
   'they carry you or they throw you), trains (rob them and '
   'pay in bounty), gunsmiths (buy, customize, clean your iron), '
   'weather (snow, storm, heat — dress for it or suffer).',
 'invention':'Arthur Morgan, Van der Linde gang, fictional '
   'states and towns, honor meter — game. Dying frontier, '
   'railroads, cattle towns, bayou and desert — real.',
}
ANIMALS={
 'whitetail deer':{'rooms':[129,135],'materials':{'deer pelt':1,'venison':2},'danger':0.1},
 'bison':{'rooms':[129],'materials':{'bison pelt':1,'meat':3},'danger':0.4},
 'grizzly bear':{'rooms':[130,135],'materials':{'bear pelt':1,'bear fat':1},'danger':0.7},
 'grey wolf':{'rooms':[130,129],'materials':{'wolf pelt':1},'danger':0.45},
 'alligator':{'rooms':[127],'materials':{'gator skin':1,'gator meat':1},'danger':0.5},
 'pronghorn':{'rooms':[132,129],'materials':{'pronghorn hide':1,'meat':1},'danger':0.15},
 'river fish (bass/catfish)':{'rooms':[127,129],'materials':{'fish':2},'danger':0.05},
 'wild horse':{'rooms':[129,132],'materials':{},'danger':0.35},
}
RECIPES={
 'deer pelt coat':{'cost':{'deer pelt':2},'wear':'winter coat'},
 'bear pelt rug':{'cost':{'bear pelt':1},'wear':'camp rug, story told on it'},
 'wolf pelt gloves':{'cost':{'wolf pelt':1},'wear':'cold-weather gloves'},
 'gator skin boots':{'cost':{'gator skin':1},'wear':'bayou boots'},
 'bison pelt blanket':{'cost':{'bison pelt':1},'wear':'camp blanket, warmest there is'},
 'camp stew':{'cost':{'venison':1,'fish':1},'wear':'morale, bellies full'},
}
CAMP={'tents':'sleep dry','provision wagon':'food and medicine stocked',
 'ammo wagon':'iron fed','horse station':'horses rested and fed',
 'campfire circle':'stories, morale, the gang holds'}
def camp_cost(part,level):
    base={'tents':60,'provision wagon':90,'ammo wagon':110,
          'horse station':80,'campfire circle':40}[part]
    return base*level
GUNSMITH={'cattleman revolver':45,'schofield revolver':84,
 'volcanic pistol':150,'carbine repeater':90,'lancaster repeater':135,
 'bolt action rifle':180,'pump shotgun':148,'gun oil and cleaning':5}
CREWS=['Grindoz','Demoz']
ROOM_SETTING={
 129:'New Hanover Heartlands: tall grass plains, Valentine '
   'livestock town on the rail line, deer and bison and wild '
   'horses on the open ground. Camp pitched where the grass '
   'bends — tents, wagons, campfire circle, built up tier by '
   'tier. Fictional state, real plains.',
 127:'Lemoyne bayou: black water, cypress and Spanish moss, '
   'gators sunning, Saint Denis gaslight past the trees — New '
   'Orleans in shape. Law with long memory; bounty posters '
   'dry on the sheriff wall.',
 130:'Ambarino Grizzlies: snow peaks, pine, Colter ghost town '
   'in the white. Grizzly and wolf country; weather is a '
   'weapon here, dress warm or die polite. Rockies in shape.',
 132:'New Austin desert: red rock, cactus, Armadillo dust and '
   'Blackwater money across the river. Pronghorn and wild '
   'horses, heat shimmer, the ferry job gone wrong in the '
   'game story. Texas and New Mexico in shape.',
 135:'Tall Trees, West Elizabeth: dark redwood forest, bear '
   'sign, deer in the fern, old grudges in the trees. '
   'Hunting ground and hiding ground both.',
}

def paint_rooms():
    st=json.load(open(STATE))
    rooms=list(st['small_rooms'].items())
    for num,text in ROOM_SETTING.items():
        name,room=rooms[num-1]
        room['rdr2_setting']={
            'added':'2026-12-20','from':'Robb',
            'words':'And I got another to add the old west days '
                    'RDR2 and all its things',
            'setting':text}
    house_io.atomic_write_json(STATE,st)

def main():
    paint_rooms()
    today=datetime.now(TZ).strftime('%Y-%m-%d')
    st={'dollars':{c:0 for c in CREWS},'stock':{c:{} for c in CREWS},
        'gear':{c:[] for c in CREWS},'honor':{c:0 for c in CREWS},
        'bounty':{c:0 for c in CREWS},
        'camp':{c:{p:0 for p in CAMP} for c in CREWS},
        'horses':{c:{'bond':1} for c in CREWS},
        'last_round':None,'rounds':0}
    if os.path.exists(OWN):
        old=json.load(open(OWN)); st.update(old)
    if st.get('last_round')==today:
        print('rdr2 already ran today',today); return
    rng=random.Random(); events=[]
    for crew in CREWS:
        roll=rng.random()
        if roll<0.3:  # hunt/fish
            animal=rng.choice(list(ANIMALS)); info=ANIMALS[animal]
            room=rng.choice(info['rooms'])
            if animal=='wild horse':
                if rng.random()<0.65:
                    st['horses'][crew]['bond']=min(4,st['horses'][crew]['bond']+1)
                    events.append(f"{crew} gentled a wild horse (room "
                                  f"{room}) — bond level "
                                  f"{st['horses'][crew]['bond']}, "
                                  "fed and brushed")
                else:
                    events.append(f"{crew} got thrown by a wild horse "
                                  f"(room {room}) — dust and lessons")
            elif rng.random()<1.0-info['danger']:
                got=[]
                for m,n in info['materials'].items():
                    st['stock'][crew][m]=st['stock'][crew].get(m,0)+n
                    got.append(f"{n} {m}")
                events.append(f"{crew} hunted {animal} (room {room}) — "
                              "took "+", ".join(got))
            else:
                events.append(f"{crew} hunted {animal} (room {room}) — "
                              "empty saddle, tracks only")
        elif roll<0.5:  # honest work / bounty hunting
            gain=rng.randint(20,70); st['dollars'][crew]+=gain
            st['honor'][crew]=min(8,st['honor'][crew]+1)
            events.append(f"{crew} worked honest — ranch hand and a "
                          f"bounty brought in alive, {gain} dollars, "
                          "honor up")
        elif roll<0.65:  # robbery: money and bounty and honor down
            gain=rng.randint(60,160); st['dollars'][crew]+=gain
            b=rng.randint(25,90); st['bounty'][crew]+=b
            st['honor'][crew]=max(-8,st['honor'][crew]-1)
            events.append(f"{crew} robbed a train — {gain} dollars, "
                          f"bounty up {b}, honor down; law remembers")
        elif roll<0.8:  # sell pelts/meat in town
            sold=0
            for m in list(st['stock'][crew]):
                n=st['stock'][crew][m]
                if n and rng.random()<0.7:
                    price={'deer pelt':6,'bison pelt':18,'bear pelt':30,
                           'wolf pelt':12,'gator skin':14,
                           'pronghorn hide':5}.get(m,2)
                    sold+=n*price; st['stock'][crew][m]=0
            st['dollars'][crew]+=sold
            events.append(f"{crew} sold pelts and meat in town — "
                          f"{sold} dollars")
        else:  # pay bounty / help stranger
            if st['bounty'][crew]>0 and st['dollars'][crew]>=st['bounty'][crew]:
                paid=st['bounty'][crew]; st['dollars'][crew]-=paid
                st['bounty'][crew]=0
                events.append(f"{crew} paid off the bounty — {paid} "
                              "dollars, head priced no more")
            else:
                st['honor'][crew]=min(8,st['honor'][crew]+1)
                events.append(f"{crew} helped a stranger on the road — "
                              "honor up, no money in it")
        # craft
        afford=[r for r,i in RECIPES.items()
                if all(st['stock'][crew].get(m,0)>=n
                       for m,n in i['cost'].items())]
        if afford and rng.random()<0.7:
            r=rng.choice(afford)
            for m,n in RECIPES[r]['cost'].items(): st['stock'][crew][m]-=n
            st['gear'][crew].append({'item':r,'date':today,
                                     'wear':RECIPES[r]['wear']})
            events.append(f"{crew} crafted {r} ({RECIPES[r]['wear']})")
        # build camp or buy iron
        built=False
        parts=[p for p in CAMP if st['camp'][crew][p]<3]
        rng.shuffle(parts)
        for part in parts:
            lvl=st['camp'][crew][part]+1; cost=camp_cost(part,lvl)
            if st['dollars'][crew]>=cost:
                st['dollars'][crew]-=cost; st['camp'][crew][part]=lvl
                events.append(f"{crew} built up camp: {part} tier "
                              f"{lvl} ({CAMP[part]}) for {cost} dollars")
                built=True; break
        if not built:
            afford=[i for i,p in GUNSMITH.items()
                    if st['dollars'][crew]>=p and i not in
                    [g['item'] for g in st['gear'][crew]]]
            if afford and rng.random()<0.6:
                item=rng.choice(afford)
                st['dollars'][crew]-=GUNSMITH[item]
                st['gear'][crew].append({'item':item,'date':today,
                                         'wear':'gunsmith iron'})
                events.append(f"{crew} bought {item} at the gunsmith "
                              f"for {GUNSMITH[item]} dollars")
            else:
                events.append(f"{crew} built nothing — "
                              f"{st['dollars'][crew]} dollars, "
                              f"bounty {st['bounty'][crew]}, "
                              f"honor {st['honor'][crew]}")
    st['last_round']=today; st['rounds']=st.get('rounds',0)+1
    st['chart']=CHART; st['animals']=ANIMALS; st['recipes']=RECIPES
    house_io.atomic_write_json(OWN,st)
    house_io.append_jsonl(LOG,{'time':datetime.now(timezone.utc).isoformat(),
        'date':today,'round':st['rounds'],'events':events,
        'dollars':st['dollars'],'honor':st['honor'],
        'bounty':st['bounty']})
    for e in events: print(e)

if __name__=='__main__': main()
