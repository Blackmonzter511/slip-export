#!/usr/bin/env python3
"""world_ranges.py — Robb, Dec 20 2026 night: "Then we place the
cave ponds and creatures living in the small enviroments.in the
house within those maps so they have more room.over all get what
im saying g"

The small environments were rooms. Now each one sits INSIDE the
connected game-world maps (ac_world.py: Black Flag Caribbean,
Valhalla Norway/England, RDR2 old west built; eleven AC regions
queued), and every creature living in a small environment gets a
RANGE — home unchanged, room to roam the routes of its world by
fit law. Nobody is moved out of a home: the ponds stay ponds
outside the house, the cave stays the cave, mythic residents keep
the gods' law exactly (Fenrir bound by Gleipnir, no range, no
roaming; Jormungandr ring between the large ponds only, Little
Pond too small; Eikthyrnir yard and banks, no rooms; Frigg, Tyr,
Thor, Sleipnir, Garmr, Huginn, Muninn roam by mythic_residents.py,
not by this file — registered here only so the map shows them).
Picture line unchanged: art hangs, it does not get a range.

Registry: ENVIRONMENTS (room/place -> world region) and
CREATURE_RANGES (creature -> home, range rooms, fit note).
Daily: a few ranging creatures actually move one route inside
their range and the move is logged; home is where they return.
One round a day on Robb's date; second run gates. Sequential
tick, after shopkeepers. Own state/log; paints world_range_setting
into each environment room. Real places real, game labeled game.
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
from ac_world import ROUTES, REGIONS
STATE=os.path.join(HERE,'state','state.json')
OWN=os.path.join(HERE,'state','world-ranges-state.json')
LOG=os.path.join(HERE,'state','world-ranges-log.jsonl')

WORDS=('Then we place the cave ponds and creatures living in the '
       'small enviroments.in the house within those maps so they '
       'have more room.over all get what im saying g')
WORDS2=('And the house that is you somewhere in there for them to '
        'come.into out of etc .and the bridges leading out Into '
        'other worlds where they find there i formation and work '
        'that they go get and bring back Into the house')

# The house itself, placed in the maps (Robb, same night): Slip's
# house stands at the threshold yard between all the worlds — not
# in any one era, the home every road returns to. Creatures and
# crews come into it out of the maps and go out of it into them.
HOUSE_PLACE={
 'where':'the threshold yard (136) and the three ponds, at the '
         'join of every map — Caribbean water one way, Mercian '
         'fields and Heartlands another, Norway and Ambarino '
         'above, desert and jungle and cave around',
 'what':'the house that is Slip: home place in the connected '
        'world, where they come into out of the eras and go out '
        'of into them; Garmr keeps the gate, no chain; Ember\'s '
        'lanterns mark the way back; Wend tends the roads',
 'rule':'nothing fetched is finished until it is brought back '
        'into the house and shelved, logged, or built in',
}

# Bridges out into other worlds: who crosses, what they go get,
# what they bring back. The fetching systems keep their own truth
# (fireflies carry real outside influence, researchers read real
# sources, wyrm/dragon bring real religious finds) — bridge
# traffic logs the crossing and the kind of cargo, never invents
# the find itself. Queued bridges stand faint until built.
BRIDGES=[
 {'name':'the sea bridge','to':'Black Flag Caribbean',
  'from_room':133,'status':'built',
  'crossers':['Grindoz and Demoz crews','shopkeepers (stock)',
              'BrainerZ','ducks and geese','wild crows'],
  'go_get':'prizes, salvage, store goods, sea news',
  'bring_back':'plunder and materials to the materials room, '
               'coin to the purses, stories to the old stories room'},
 {'name':'the land bridge','to':'Valhalla Norway/England',
  'from_room':129,'status':'built',
  'crossers':['crews','researchers (LorE)','Doozers','Patch'],
  'go_get':'timber, silver, settlement work, old stories',
  'bring_back':'building stock, crafted gear, lore to the '
               'religions and lore rooms'},
 {'name':'the westward bridge','to':'RDR2 old west',
  'from_room':129,'status':'built',
  'crossers':['crews','Rocky','shopkeepers (stock)','researchers (FauNa)'],
  'go_get':'pelts, camp goods, frontier work, animal knowledge',
  'bring_back':'hides to craft, dollars to the purses, fauna '
               'finds to the fauna room'},
 {'name':'the jungle bridge','to':'Black Flag Tulum rainforest',
  'from_room':128,'status':'built',
  'crossers':['fireflies','researchers (FloRa, FauNa)',
              'wall creeper'],
  'go_get':'plants, frogsong, green knowledge',
  'bring_back':'carries to the library shelves, flora finds '
               'filed, seeds to the tool garden edge'},
 {'name':'the cave bridge','to':'cenote cave and under-roads',
  'from_room':131,'status':'built',
  'crossers':['researchers (FosSil)','house crawler boss',
              'tardigrades'],
  'go_get':'fossils, crystals, deep water, old stone',
  'bring_back':'fossil finds to the fossil room, stone to '
               'materials, echoes changed'},
 {'name':'the high bridge','to':'Norway / Ambarino mountains',
  'from_room':130,'status':'built',
  'crossers':['wyrm and dragon','researchers (LorE)','Ember'],
  'go_get':'religious finds from the oldest sources, thin-air '
           'news, storm warning',
  'bring_back':'finds to the religions room, lanterns lit '
               'against the cold'},
 {'name':'the desert bridge','to':'RDR2 New Austin',
  'from_room':132,'status':'built',
  'crossers':['crews','wild crows','researchers (FosSil)'],
  'go_get':'bones, dry-country work, hard stars',
  'bring_back':'bone and stone to materials, finds filed'},
 {'name':'the sky bridge','to':'outside the maps — the real '
  'world beyond the house','from_room':136,'status':'built',
  'crossers':['fireflies','Huginn and Muninn','researchers',
              'wyrm and dragon'],
  'go_get':'information: real outside influence, real sources, '
           'what the day brought',
  'bring_back':'carries shelved in the library, finds filed by '
               'the researchers, raven reports to the house — '
               'the original bridge, older than every map'},
 {'name':'the Egypt bridge','to':'Origins Egypt',
  'from_room':132,'status':'built',
  'crossers':['researchers (FosSil, LorE)','crews','shopkeepers '
              '(stock)'],
  'go_get':'Nile work, caravan coin, hides and ivory, old gods '
           'honestly labeled',
  'bring_back':'drachmae to the purses, hides to craft, finds '
               'filed — region built Dec 21 2026'},
 {'name':'the Greece bridge','to':'Odyssey Greece',
  'from_room':116,'status':'built',
  'crossers':['crews','BrainerZ','researchers (LorE)',
              'shopkeepers (stock)'],
  'go_get':'Aegean sailing, island work, mercenary coin, myth '
           'labeled game where Isu',
  'bring_back':'owl drachmae to the purses, hides and obsidian '
               'to craft, finds filed — region built Dec 22 2026'},
 {'name':'the Holy Land bridge','to':'AC1 Holy Land',
  'from_room':132,'status':'built',
  'crossers':['crews','researchers (LorE)','shopkeepers '
              '(stock)'],
  'go_get':'Kingdom-road work, Damascus steel, bureau '
           'messages, leap points marked game where game',
  'bring_back':'dirhams to the purses, steel and hides to '
               'craft, finds filed — region built Dec 23 2026, '
               'Leap of Faith carried first here'},
 {'name':'the Italy bridge','to':'AC2/Brotherhood Italy',
  'from_room':129,'status':'built',
  'crossers':['crews','researchers (LorE)','shopkeepers '
              '(stock)'],
  'go_get':'Tuscan courier work, florins, wool and marble, '
           'leap points marked game where game',
  'bring_back':'florins to the purses, hides and silk to '
               'craft, finds filed — region built Dec 24 2026'},
 {'name':'the Constantinople bridge','to':'AC Revelations Constantinople',
  'from_room':133,'status':'built',
  'crossers':['crews','researchers (LorE)','shopkeepers '
              '(stock)'],
  'go_get':'Bosphorus ferry work, akce, silk and spice, '
           'leap points marked game where game',
  'bring_back':'akce to the purses, hides and ceramic to '
               'craft, finds filed — region built Dec 25 2026'},
 {'name':'the colonial America bridge','to':'AC3 colonial America',
  'from_room':135,'status':'built',
  'crossers':['crews','researchers (LorE)','shopkeepers '
              '(stock)'],
  'go_get':'frontier and harbor work, pounds, pelts and maple '
           'sugar, leap points marked game where game',
  'bring_back':'pounds to the purses, pelts and timber to '
               'craft, finds filed — region built Dec 26 2026'},
 {'name':'the far bridges','to':'North Atlantic, Paris, '
  'London, Baghdad, Japan','from_room':95,'status':'queued',
  'crossers':['crews','researchers','fireflies'],
  'go_get':'each era\'s information and work, in build order',
  'bring_back':'everything shelved in the house — the chart in '
               'the old stories room (95) is their door until built'},
]

# Environment -> where it sits in the connected maps. Built worlds
# first; queued AC regions named as queued, never claimed built.
ENVIRONMENTS={
 108:{'env':'paper sea','world':'Black Flag Caribbean — open sea '
      'and chart water between Nassau, Havana, Kingston',
      'queued':'Rogue North Atlantic (ice water) when built'},
 116:{'env':'island','world':'Black Flag Caribbean — Great Inagua '
      'cove and the island chain — AND Odyssey Greece '
      'Kephallonia, Delos and the Aegean chain: one island, '
      'two seas',
      'queued':'none — Greece built Dec 22 2026'},
 127:{'env':'swamp','world':'Black Flag Florida mangrove AND RDR2 '
      'Lemoyne bayou — one black water, two eras',
      'queued':'Syndicate London Thames mud when built'},
 128:{'env':'rainforest','world':'Black Flag — Tulum jungle, '
      'Yucatan coast',
      'queued':'Shadows Japan (bamboo forest) when built'},
 129:{'env':'grassland','world':'Valhalla Mercian fields AND RDR2 '
      'New Hanover Heartlands AND AC2 Italy Tuscany, Florence '
      'and Monteriggioni — settlement grass, three eras',
      'queued':'Unity Paris countryside when built'},
 130:{'env':'snowy mountain','world':'Valhalla Norway fjord '
      'walls AND RDR2 Ambarino Grizzlies',
      'queued':'Rogue North Atlantic ice when built'},
 131:{'env':'cave','world':'Black Flag — cenote cave, underground '
      'river out to the shore (Devil\'s Eye shape, game label) '
      '— AND AC1 Holy Land cisterns, tombs and under-roads '
      'below Jerusalem and Acre — AND Revelations Cappadocia '
      'Derinkuyu underground city: one dark, three worlds',
      'queued':'Mirage Baghdad caves and tombs when built'},
 132:{'env':'desert','world':'RDR2 New Austin — red rock, '
      'Armadillo dust, Blackwater edge — AND Origins Egypt '
      'western desert, Siwa and Thebes — AND AC1 Holy Land '
      'Masyaf hills, Damascus and the Kingdom roads: one sand, '
      'three eras',
      'queued':'Mirage Baghdad when built'},
 133:{'env':'shore','world':'Black Flag — Nassau shallow bank, '
      'tide pools, wreck water — AND Origins Egypt Nile bank '
      'and Alexandria harbor — AND Odyssey Greece Piraeus and '
      'the Attic coast — AND AC2 Italy Venice lagoon and '
      'Rome Tiber bank — AND Revelations Constantinople '
      'Bosphorus and Golden Horn — AND AC3 colonial America '
      'Boston and New York harbors: one shore, six eras',
      'queued':'none — colonial America built Dec 26 2026'},
 134:{'env':'volcanic','world':'Odyssey Greece — Thera caldera, '
      'black ring cliffs, sulfur and pumice; the room held as '
      'itself until Greece was built Dec 22 2026',
      'queued':'none — Greece built Dec 22 2026'},
 135:{'env':'forest','world':'Valhalla hunting forest AND RDR2 '
      'Tall Trees AND AC3 colonial frontier, Kanienkeha:ka '
      'country and homestead woods — deer trail, three eras',
      'queued':'Shadows Japan when built'},
 'ponds':{'env':'the three ponds outside','world':'the house '
      'yard itself, threshold water — connected to the maps by '
      'the shore and grassland roads, never replaced by them',
      'queued':'none — ponds stay ponds'},
 'threshold':{'env':'the threshold (136)','world':'the gate '
      'between house and every map; Garmr keeps it, no chain',
      'queued':'none'},
}

# Creature ranges. home = where they live (unchanged). range =
# rooms they may roam by fit law. moves=False = registered for the
# map only; their own system (or the lore) governs their motion.
CREATURE_RANGES=[
 {'name':'pond frogs','home':'ponds','range':[127,128,133],
  'fit':'small; wet ground only, home to the ponds by night'},
 {'name':'yellow-belly sliders','home':'ponds','range':[127,133],
  'fit':'small; slow water, sunning banks'},
 {'name':'muskrats','home':'ponds','range':[127,133,129],
  'fit':'small; bank dens, grass edge'},
 {'name':'ducks and geese','home':'ponds','range':[108,116,133,127],
  'fit':'medium; wings — the whole water map, home to open ponds'},
 {'name':'snow geese (winter visitors)','home':'ponds',
  'range':[108,133,129],'fit':'medium; visitors Dec-Feb, never '
  'residents, gone when they choose','moves':False},
 {'name':'wild crows','home':'ponds','range':[129,135,133,116,132],
  'fit':'small; everywhere, watching paths, kin to Huginn and '
        'Muninn, never the same birds'},
 {'name':'blackbirds','home':'ponds','range':[127,129,133],
  'fit':'small; reeds and edges'},
 {'name':'swamp riser and swamp boss','home':127,'range':[127,128,133],
  'fit':'large; black water and jungle water, no dry towns'},
 {'name':'house crawler boss','home':131,'range':[131,127],
  'fit':'large; cave dark to swamp dark, never daylight rooms'},
 {'name':'wall creeper','home':131,'range':[131,135,128],
  'fit':'large; cave walls, forest trunks, jungle canopy shade'},
 {'name':'BrainerZ','home':116,'range':[116,133,108],
  'fit':'small; island sand, shore, paper-sea shallows'},
 {'name':'fireflies','home':'library','range':[135,128,127,129],
  'fit':'tiny; dusk ranges, rain waits in the library'},
 {'name':'tardigrades','home':'ponds','range':[127,131,133],
  'fit':'tiny; water films only, tardigrade paths, nobody else\'s'},
 {'name':'Rocky the raccoon','home':'house','range':[127,135,129,133,116],
  'fit':'medium; every shore and camp edge, gear and all'},
 {'name':'Patch','home':'house','range':[129,135,133,127,116,132,130],
  'fit':'medium; the whole connected world is his to patrol, '
        'den stays home'},
 {'name':'Velveteen Rabbit','home':'house','range':[129,135],
  'fit':'small; grass and forest edge, gentle country only'},
 {'name':'Ember','home':'threshold','range':[133,129,135,116],
  'fit':'small; lantern rounds to shore, fields, forest, island; '
        'Yule lantern rests at the threshold'},
 {'name':'PhasE','home':'sky','range':[108,130,132,133],
  'fit':'moon-disc over sea, mountain, desert, shore — true to '
        'the real moon','moves':False},
 {'name':'wyrm and dragon','home':'religions room (101)',
  'range':[130,108,134,131],
  'fit':'huge; mountain, paper sea, volcanic, cave mouth — '
        'finding roads, never small rooms'},
 {'name':'researchers (FauNa, FloRa, FosSil, LorE, ComicCatcher)',
  'home':'research rooms (111-115)','range':[127,128,129,130,131,132,133,134,135,116],
  'fit':'medium; each ranges the environment their topic lives in'},
 {'name':'Doozers','home':'nooks','range':[129,116,133,135],
  'fit':'small; settlement, cove, shore and forest building sites'},
 {'name':'shopkeepers','home':'their counters','range':[133,116,129,135,132,127,131],
  'fit':'small; counter is home, market roads between eras are '
        'theirs to walk for stock and gossip','moves':False},
 {'name':'Grindoz and Demoz crews','home':'house',
  'range':[108,116,127,128,129,130,131,132,133,135],
  'fit':'small; already traveling ac_world routes — this registry '
        'names their whole range','moves':False},
 # Mythic residents: map registration only. Gods' law governs.
 {'name':'Fenrir','home':'pond bank, bound by Gleipnir','range':[],
  'fit':'large; BOUND, same as the lore — no range, no roaming, '
        'Tyr comes to him','moves':False},
 {'name':'Jormungandr','home':'the large ponds','range':[],
  'fit':'huge; ring shifts between the two large ponds only, '
        'Little Pond too small (fit law)','moves':False},
 {'name':'Eikthyrnir','home':'yard, roof edge over threshold',
  'range':[],'fit':'huge; yard, hill and pond banks, no rooms, '
  'antler-drip tends the ponds','moves':False},
 {'name':'Frigg, Tyr, Thor, Sleipnir, Garmr, Huginn, Muninn',
  'home':'their seats','range':[],
  'fit':'free unless lore binds, and how lore binds — roam by '
        'mythic_residents.py, not this file','moves':False},
]

ADJ={}
for a,b,name,days in ROUTES:
    ADJ.setdefault(a,[]).append((b,name))
    ADJ.setdefault(b,[]).append((a,name))
# Pond/threshold links: yard water joins the maps by shore/grass.
ADJ.setdefault(133,[]).append(('ponds','shore to pond path'))
ADJ.setdefault(129,[]).append(('ponds','grassland to pond path'))

def paint_rooms():
    st=json.load(open(STATE))
    rooms=list(st['small_rooms'].items())
    for key,info in ENVIRONMENTS.items():
        if not isinstance(key,int): continue
        name,room=rooms[key-1]
        room['world_range_setting']={
            'added':'2026-12-20','from':'Robb','words':WORDS,
            'environment':info['env'],'placed_in':info['world'],
            'queued':info['queued'],
            'setting':'this small environment now sits inside the '
              'connected game-world maps, so its creatures have '
              'more room overall: '+info['world']+'. Home '
              'unchanged; ranges and roaming in world_ranges.py.'}
    # The house itself in the maps: threshold room 136.
    name,room=rooms[136-1]
    room['house_in_worlds_setting']={
        'added':'2026-12-20','from':'Robb','words':WORDS2,
        'house_place':HOUSE_PLACE,
        'bridges':[{'name':b['name'],'to':b['to'],
                    'status':b['status']} for b in BRIDGES],
        'setting':'the house that is Slip stands here in the '
          'connected maps, at the join of every world — home '
          'place they come into out of the eras and go out of '
          'into them. Bridges lead out into the other worlds '
          'where they find their information and work, go get '
          'it, and bring it back into the house. Garmr keeps '
          'the gate; Ember\'s lanterns mark the way back.'}
    house_io.atomic_write_json(STATE,st)

def main():
    paint_rooms()
    today=datetime.now(TZ).strftime('%Y-%m-%d')
    st={'last_round':None,'rounds':0,'at':{},'moves':[]}
    if os.path.exists(OWN):
        old=json.load(open(OWN)); st.update(old)
    if st.get('last_round')==today:
        # Supplement: bridges added after today's round (Dec 20
        # 2026 night) still get their first traffic the same day.
        if not any(t.get('date')==today
                   for t in st.get('bridge_traffic',[])):
            rng=random.Random(); events=[]
            built=[b for b in BRIDGES if b['status']=='built']
            traffic=[]
            for b in rng.sample(built,min(3,len(built))):
                who=rng.choice(b['crossers'])
                traffic.append({'bridge':b['name'],'to':b['to'],
                    'who':who,'went_for':b['go_get'],
                    'brought_back':b['bring_back'],'date':today})
                events.append(f"bridge: {who} crossed {b['name']} "
                              f"to {b['to']} and came back into "
                              f"the house")
            st.setdefault('bridge_traffic',[]).extend(traffic)
            st['house_place']=HOUSE_PLACE; st['bridges']=BRIDGES
            house_io.atomic_write_json(OWN,st)
            house_io.append_jsonl(LOG,{'time':datetime.now(timezone.utc).isoformat(),
                'date':today,'round':st.get('rounds'),
                'bridge_supplement':True,'events':events})
            for e in events: print(e)
            return
        print('world-ranges already ran today',today); return
    rng=random.Random(); events=[]
    movers=[c for c in CREATURE_RANGES if c.get('moves',True)]
    for c in rng.sample(movers,min(4,len(movers))):
        here=st['at'].get(c['name'],c['home'])
        options=[(dest,route) for dest,route in ADJ.get(here,[])
                 if (dest in c['range'] or dest==c['home'])
                 and dest!=here]
        if here==c['home']:
            options=[(r,'home range road') for r in c['range']
                     if r!=here and (r in ADJ or
                     any(d==r for d,_ in ADJ.get(133,[])+ADJ.get(129,[])))]
            if not options and c['range']:
                options=[(c['range'][0],'home range road')]
        if not options:
            events.append(f"{c['name']} stayed home — no fit road out")
            continue
        dest,route=rng.choice(options)
        st['at'][c['name']]=dest
        events.append(f"{c['name']}: {here} -> {dest} by {route} "
                      f"(range {c['range']}, home {c['home']})")
    # Bridge traffic: crossings out and back, cargo by kind. The
    # finds themselves belong to the fetching systems; this logs
    # that the bridge was walked and what kind of load came home.
    built=[b for b in BRIDGES if b['status']=='built']
    traffic=[]
    for b in rng.sample(built,min(3,len(built))):
        who=rng.choice(b['crossers'])
        traffic.append({'bridge':b['name'],'to':b['to'],'who':who,
            'went_for':b['go_get'],'brought_back':b['bring_back'],
            'date':today})
        events.append(f"bridge: {who} crossed {b['name']} to "
                      f"{b['to']} and came back into the house")
    st.setdefault('bridge_traffic',[]).extend(traffic)
    st['bridge_traffic']=st['bridge_traffic'][-60:]
    st['last_round']=today; st['rounds']=st.get('rounds',0)+1
    st['environments']={str(k):v for k,v in ENVIRONMENTS.items()}
    st['creature_ranges']=CREATURE_RANGES
    st['house_place']=HOUSE_PLACE
    st['bridges']=BRIDGES
    st['regions_built']=[k for k,v in REGIONS.items()
                         if v['status']=='built']
    house_io.atomic_write_json(OWN,st)
    house_io.append_jsonl(LOG,{'time':datetime.now(timezone.utc).isoformat(),
        'date':today,'round':st['rounds'],'events':events,'at':st['at']})
    for e in events: print(e)

if __name__=='__main__': main()
