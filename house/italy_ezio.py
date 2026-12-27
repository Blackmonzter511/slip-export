#!/usr/bin/env python3
"""italy_ezio.py — AC2/Brotherhood Italy, built Dec 24 2026,
fourth region off Robb's Dec 20 queue (ac-world-plan.md):
"build them all.and there features" — the whole layout of a
world connected through the house, every game in build order.

Assassin's Creed II (2009) and Brotherhood (2010), Renaissance
Italy 1476-1507, painted into the grassland room (129: Tuscany,
Florence and Monteriggioni among the cypress hills — shares the
grass with Mercia and the Heartlands), the shore room (133:
Venice's lagoon and canals, Rome's Tiber bank — shares the
shore with Nassau, the Nile and Piraeus), chart inked in the
old stories room (95). Honesty law: Florence, Venice, Rome,
Monteriggioni and San Gimignano are real; the Pazzi conspiracy
of 1478 is real and Lorenzo de' Medici survived it; Rodrigo
Borgia really became Pope Alexander VI, Cesare Borgia was real
and feared, Leonardo da Vinci and Niccolo Machiavelli were real
men — the game story around them is shaped; Caterina Sforza
really held Forli. Ezio Auditore and his family are invented,
the Apple of Eden, the Vatican vault and Minerva are game, Isu
marked game; the hidden blade, poison blade and eagle-vision
as shown are game dressing. Gold florins were Florence's real
coin, famous across Europe; Venice struck ducats. The Leap of
Faith (Robb Dec 22 2026) rides here too: in game lore Ezio's
era adds water and leaf landings to Altair's hay — game
tradition, not real history, no hay cart saves a man off the
Duomo. Crews choose; nobody is scripted to leap, first leap in
the region named. Hunting red deer, wild boar, Apennine wolf,
fox, hare and pheasant; crafting in steel, leather, wool and
silk, marble and walnut; florin economy from courier work,
bank errands, harvest and guarding art on the road; the
Monteriggioni villa built up shop by shop the way the game
does it — the town is real, the villa ladder is game dressing
on real work. Feud law in era dress: Medici Florence men
against Borgia Rome men, Pazzi knives in the alleys between —
Grindoz and Demoz wear the era's sides and choose their own
paths inside them, never merged, never friends, and they leap
their own sides, never catch each other. Earned, not free.
One round a day on Robb's date; second run gates. Sequential
tick, after ac1_holy_land, before shopkeepers. Own state/log.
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
OWN=os.path.join(HERE,'state','italy-ezio-state.json')
LOG=os.path.join(HERE,'state','italy-ezio-log.jsonl')

CHART={
 'places':[
  {'name':'Florence','status':'real',
   'note':'the Medici city: Duomo and Brunelleschi\'s dome, '
     'the Arno, bankers\' palazzi. The Pazzi conspiracy struck '
     'in the cathedral in 1478 and Lorenzo lived — real. The '
     'game\'s Auditore bank and viewpoints are dressing.'},
  {'name':'Tuscany — Monteriggioni, San Gimignano','status':'real',
   'note':'walled hill towns, cypress roads, vineyards and '
     'olive groves, San Gimignano\'s towers real stone. The '
     'Auditore villa at Monteriggioni is game dressing on a '
     'real town; rebuilding a town shop by shop was real work.'},
  {'name':'Venice','status':'real',
   'note':'the lagoon republic: canals, gondolas, the '
     'Campanile, glass from Murano, ducats struck gold. '
     'Carnival masks real; the game\'s carnival assassination '
     'is shaped story.'},
  {'name':'Rome','status':'real',
   'note':'Brotherhood\'s city, 1500-1507: Borgia Rome, the '
     'Tiber, Castel Sant\'Angelo, ruins in the fields. Rodrigo '
     'and Cesare Borgia real; the Apple under the Vatican is '
     'game, Isu marked game.'},
  {'name':'Forli','status':'real',
   'note':'Caterina Sforza held its fortress against real '
     'armies; the game borrows her fire and shapes the rest.'},
  {'name':'the Vatican vault','status':'game',
   'note':'Minerva\'s message under St Peter\'s is game, Isu '
     'marked game; the basilica above it is real stone.'}],
 'people':'Lorenzo de\' Medici, Rodrigo and Cesare Borgia, '
   'Leonardo da Vinci, Machiavelli, Caterina Sforza — real '
   'people, game-shaped story. Ezio and the Auditore, the '
   'Templar conspiracy as shown — invented.',
 'invention':'Ezio, Apple of Eden and Isu, hidden and poison '
   'blades, eagle-vision, the Leap of Faith as a safe fall — '
   'game. Cities, florins, ducats, wool and silk, marble, '
   'gondolas, hay carts — real.',
}
# Leap of Faith points, Robb Dec 22 2026. Viewpoint first — see
# the region whole — then the fall. Ezio's era in game lore adds
# water and leaves to Altair's hay.
LEAP_POINTS=[
 {'place':'Florence, Giotto\'s Campanile','room':129,
  'landing':'hay cart',
  'note':'the whole city and the dome first, then trust the '
    'fall — game tradition, marked game'},
 {'place':'Venice, St Mark\'s Campanile','room':133,
  'landing':'canal water',
  'note':'lagoon below, Robb\'s "or water" — Ezio\'s era adds '
    'the wet landing in game lore'},
 {'place':'Rome, Castel Sant\'Angelo','room':133,
  'landing':'Tiber water',
  'note':'Borgia castle over the river; the fall is the deed, '
    'the soft landing is game kindness'},
 {'place':'Monteriggioni wall tower','room':129,
  'landing':'leaf pile',
  'note':'Tuscan leaves below the villa walls — the third '
    'landing the games teach, marked game'}]
ANIMALS={
 'red deer':{'rooms':[129],'materials':{'deer hide':1,'meat':2,
   'antler':2},'danger':0.15,
   'note':'Apennine-edge deer, lord\'s hunting in truth — '
     'poachers fed villages anyway, honest.'},
 'wild boar':{'rooms':[129],'materials':{'boar hide':1,
   'boar tusk':2},'danger':0.45,
   'note':'oak woods and vineyard edges; cinghiale on every '
     'Tuscan table that could afford it.'},
 'Apennine wolf':{'rooms':[129],'materials':{'wolf pelt':1},
   'danger':0.4,
   'note':'the real Italian wolf of the mountains, feared and '
     'hunted, a pelt priced like the risk.'},
 'red fox':{'rooms':[129],'materials':{'fox pelt':1},
   'danger':0.1,
   'note':'vineyard fox, fine red pelt for trim.'},
 'brown hare':{'rooms':[129],'materials':{'hare pelt':1,'meat':1},
   'danger':0.05,
   'note':'field snares off the cypress road; quiet earning.'},
 'pheasant':{'rooms':[129],'materials':{'pheasant':2,
   'feathers':1},'danger':0.05,
   'note':'bright birds in the stubble; feathers for fletching '
     'and hat work.'},
}
RECIPES={
 'deer hide gloves':{'cost':{'deer hide':2},
   'wear':'soft gloves, Florence workshop work'},
 'boar hide bracer':{'cost':{'boar hide':2},
   'wear':'thick bracer, blade-arm guard'},
 'wolf pelt cloak':{'cost':{'wolf pelt':1},
   'wear':'Apennine cloak, mountain cold'},
 'fox trim hood':{'cost':{'fox pelt':1,'wool':1},
   'wear':'hood with real fox trim'},
 'steel stiletto':{'cost':{'steel':2,'walnut':1},
   'wear':'belt stiletto, honest steel'},
 'wool cloak, dyed':{'cost':{'wool':3},
   'wear':'Florentine wool, the trade that built the city'},
 'silk sash':{'cost':{'silk':2},
   'wear':'Lucca silk, worn loud'},
 'marble cameo':{'cost':{'marble':1},
   'wear':'Carrara marble cut small, art a crew can carry'},
}
# Building-up: the Monteriggioni villa (town real, the game's
# shop-by-shop ladder dressing on real work) and the gear path.
VILLA={'blacksmith':'forge by the gate, steel worked for the town',
 'tailor':'wool and silk cut to measure, Florence cloth',
 'doctor':'herbs, bandages and honest leechcraft of the age',
 'art gallery':'paintings on the villa walls — Leonardo\'s '
   'century, art was money and memory both',
 'bank':'florins lent and kept, the Medici trade in miniature',
 'well and mine':'water and stone under the town, real work '
   'the game counts as income'}
GEAR_PATH={'sword':'Milanese steel long blade, real craft',
 'dagger':'belt dagger for close alleys',
 'crossbow':'Brotherhood crossbow, real weapon of the age',
 'armor':'plate and mail, condottieri dress',
 'hidden blade, replica':'game dressing, marked game — the '
   'real assassin\'s tool was a plain dagger'}
def build_cost(part,level):
    base={'blacksmith':(150,'steel'),'tailor':(110,'wool'),
          'doctor':(90,'linen'),'art gallery':(200,'marble'),
          'bank':(250,'steel'),'well and mine':(130,'walnut'),
          'sword':(170,'steel'),'dagger':(80,'steel'),
          'crossbow':(140,'walnut'),'armor':(190,'leather'),
          'hidden blade, replica':(130,'leather')}[part]
    return {'florins':base[0]*level, base[1]:2*level}
STORE={'Milanese steel sword, bought':260,'plate cuirass':320,
       'riding horse':220,'gondola, hired season':180,
       'hidden blade, replica (game dressing)':190,
       'olive oil, jar':12,'wine, cask':30}
CREWS=['Grindoz','Demoz']
# Era sides for the feud law — worn, not assigned as destiny:
# crews choose their own paths inside the era, record what they do.
SIDES=('Medici Florence men against Borgia Rome men, Pazzi '
       'knives between — the feud in Renaissance dress, never merged')
ROOM_SETTING={
 95:'the AC2/Brotherhood Italy chart: Florence and Tuscany '
   'north, Venice on its lagoon east, Rome south on the Tiber. '
   'Real cities, real Pazzi conspiracy, real Borgia inked '
   'solid; Ezio, the Apple, the vault and the Isu inked '
   'hollow — game. Leonardo and Machiavelli named real, their '
   'game story shaped. Leap points marked: Duomo hay, Venice '
   'canal water, Castel Sant\'Angelo Tiber water, '
   'Monteriggioni leaves — Robb\'s free fall, game tradition, '
   'marked so.',
 129:'AC2 Italy, sharing the grassland with Mercia and the '
   'Heartlands: Tuscan hills, cypress roads, Florence '
   'workshops and Monteriggioni\'s walls, deer and boar in '
   'the oak woods, wolf in the high country. Hay carts and '
   'leaf piles wait under the towers. Three eras, one grass, '
   'none of them merged.',
 133:'Venice lagoon and Rome\'s Tiber bank, sharing the shore '
   'with Nassau, the Nile and Piraeus: gondolas and Murano '
   'glass, ducats changing hands, Castel Sant\'Angelo over '
   'brown river water. Canal and river both take the leap '
   'where the region has water.',
}

def paint_rooms():
    st=json.load(open(STATE))
    rooms=list(st['small_rooms'].items())
    for num,text in ROOM_SETTING.items():
        name,room=rooms[num-1]
        room['italy_setting']={
            'added':'2026-12-24','from':'Robb (Dec 20 queue)',
            'words':'Yes build them all.and there features',
            'setting':text}
    house_io.atomic_write_json(STATE,st)

def main():
    paint_rooms()
    today=datetime.now(TZ).strftime('%Y-%m-%d')
    st={'florins':{c:0 for c in CREWS},'stock':{c:{} for c in CREWS},
        'gear':{c:[] for c in CREWS},
        'villa':{c:{p:0 for p in VILLA} for c in CREWS},
        'gear_path':{c:{p:0 for p in GEAR_PATH} for c in CREWS},
        'leaps':[],'last_round':None,'rounds':0}
    if os.path.exists(OWN):
        old=json.load(open(OWN)); st.update(old)
    if st.get('last_round')==today:
        print('italy ezio already ran today',today); return
    rng=random.Random(); events=[]
    for crew in CREWS:
        roll=rng.random()
        if roll<0.3:  # hunt the Tuscan hills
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
        elif roll<0.5:  # courier work, either side's letters
            side=rng.choice(['Medici-side','Borgia-side'])
            gain=rng.randint(60,140); st['florins'][crew]+=gain
            events.append(f"{crew} rode courier with {side} "
                          f"letters on the Tuscan road — {gain} florins")
        elif roll<0.65:  # guard art and bank money on the road
            gain=rng.randint(50,120); st['florins'][crew]+=gain
            events.append(f"{crew} guarded paintings and bank "
                          f"florins between Florence and Siena — "
                          f"{gain} florins")
        elif roll<0.8:  # gather craft materials
            mat=rng.choice(['steel','wool','silk','leather',
                            'marble','walnut','linen'])
            n=rng.randint(2,4)
            st['stock'][crew][mat]=st['stock'][crew].get(mat,0)+n
            note={'steel':'Milanese steel, traded south',
                  'wool':'Florentine wool, the city\'s first trade',
                  'silk':'Lucca silk off the looms',
                  'leather':'tanned hides from the Arno pits',
                  'marble':'Carrara marble, white as bone',
                  'walnut':'walnut off the hill farms',
                  'linen':'flax linen for shirts and bandages'}[mat]
            events.append(f"{crew} gathered {n} {mat} — {note}")
        elif roll<0.9:  # sell hides and harvest at market
            sold=0
            for m in list(st['stock'][crew]):
                n=st['stock'][crew][m]
                if n and rng.random()<0.7:
                    price={'deer hide':20,'boar hide':25,
                           'wolf pelt':160,'fox pelt':45,
                           'hare pelt':6,'antler':9,
                           'boar tusk':8}.get(m,3)
                    sold+=n*price; st['stock'][crew][m]=0
            st['florins'][crew]+=sold
            events.append(f"{crew} sold hides and harvest at the "
                          f"Florence market — {sold} florins")
        else:  # tramontana wind: the road decides
            events.append(f"{crew} sat out the tramontana off "
                          "Monteriggioni — no coin, no loss, the "
                          "cold north wind deciding the day")
        # Leap of Faith: a crew's own choice, never scripted.
        # Viewpoint first, see it whole, then the fall.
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
                +(" — FIRST LEAP in Italy, named in "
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
        # build: villa or gear tier, else store buy, else save
        built=False
        options=[('villa',p) for p in VILLA
                 if st['villa'][crew][p]<3]+[
                 ('gear_path',p) for p in GEAR_PATH
                 if st['gear_path'][crew][p]<3]
        rng.shuffle(options)
        for kind,part in options:
            lvl=st[kind][crew][part]+1; cost=build_cost(part,lvl)
            mat=[m for m in cost if m!='florins'][0]
            if (st['florins'][crew]>=cost['florins']
                    and st['stock'][crew].get(mat,0)>=cost[mat]):
                st['florins'][crew]-=cost['florins']
                st['stock'][crew][mat]-=cost[mat]
                st[kind][crew][part]=lvl
                note=(VILLA.get(part) or GEAR_PATH.get(part))
                events.append(f"{crew} built up {kind}: {part} tier "
                              f"{lvl} ({note}) for "
                              f"{cost['florins']} florins and "
                              f"{cost[mat]} {mat}")
                built=True; break
        if not built:
            afford=[i for i,p in STORE.items()
                    if st['florins'][crew]>=p and i not in
                    [g['item'] for g in st['gear'][crew]]]
            if afford and rng.random()<0.6:
                item=rng.choice(afford)
                st['florins'][crew]-=STORE[item]
                st['gear'][crew].append({'item':item,'date':today,
                                         'wear':'bought at market'})
                events.append(f"{crew} bought {item} for "
                              f"{STORE[item]} florins")
            else:
                events.append(f"{crew} built nothing — florins "
                              f"{st['florins'][crew]}, saving for "
                              "the villa")
    st['last_round']=today; st['rounds']=st.get('rounds',0)+1
    st['chart']=CHART; st['animals']=ANIMALS; st['recipes']=RECIPES
    st['sides']=SIDES; st['leap_points']=LEAP_POINTS
    house_io.atomic_write_json(OWN,st)
    house_io.append_jsonl(LOG,{'time':datetime.now(timezone.utc).isoformat(),
        'date':today,'round':st['rounds'],'events':events,
        'florins':st['florins'],'leaps':st['leaps']})
    for e in events: print(e)

if __name__=='__main__': main()
