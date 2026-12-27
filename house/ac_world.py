#!/usr/bin/env python3
"""ac_world.py — Robb, Dec 20 2026 evening: "Yes we will connect
the whole layout of a world for them throughout the house and its
environments using all the ac games layouts an things that happen
in those games.."

The connected world framework: every AC game layout registered to
house environments (plan in ac-world-plan.md, staged over daily
builds), routes joining the BUILT environments, crews traveling
them — travel takes days, nothing teleports, no route to an
unbuilt place. Honesty law: real places real, game invention
labeled game, Isu marked game everywhere. One travel round a day
on Robb's date; second run gates. Sequential tick. Own state/log;
paints the hub chart into the old stories room (95).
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
OWN=os.path.join(HERE,'state','ac-world-state.json')
LOG=os.path.join(HERE,'state','ac-world-log.jsonl')

REGIONS={
 'black-flag-caribbean':{'game':'AC IV Black Flag','status':'built',
   'rooms':[108,116,127,128,131,133],
   'real':'Nassau, Havana, Kingston, pardon, blockade, currents',
   'game':'Kenway, Observatory, Isu, Jackdaw upgrade path'},
 'valhalla-norway-england':{'game':'AC Valhalla','status':'built',
   'rooms':[95,129,130,135],
   'real':'Mercia, East Anglia, Northumbria, Wessex, rivers, raids',
   'game':'Eivor, Ravensthorpe, Isu gods, bear/stag mounts'},
 'rdr2-old-west':{'game':'Red Dead Redemption 2','status':'built',
   'rooms':[129,127,130,132,135],
   'real':'dying frontier, railroads, cattle towns, bayou, desert',
   'game':'Arthur Morgan, Van der Linde gang, fictional states, honor meter'},
 'origins-egypt':{'game':'AC Origins','status':'built',
   'rooms':[132,133],'real':'Alexandria, Memphis, Thebes, Siwa, '
   'Nile, drachmae, feluccas',
   'game':'Bayek, Order of the Ancients, Isu tombs, Senu'},
 'odyssey-greece':{'game':'AC Odyssey','status':'built',
   'rooms':[116,133,134],
   'real':'Athens, Sparta, Corinth, Delphi, Delos, Kephallonia, '
   'Thera, Peloponnesian War, triremes, owl drachmae',
   'game':'Kassandra/Alexios, Cult of Kosmos, Spear of Leonidas, '
   'mythical creatures as Isu, Adrestia path'},
 'ac1-holy-land':{'game':'AC1','status':'built','rooms':[132,131],
   'real':'Masyaf, Jerusalem, Acre, Damascus, Third Crusade 1191, '
   'Saladin, Richard I, Sinan, dirhams, Damascus steel',
   'game':'Altair, Al Mualim, Apple of Eden, hidden blade, '
   'Leap of Faith as a safe fall'},
 'italy-ezio':{'game':'AC2/Brotherhood','status':'built',
   'rooms':[129,95,133],
   'real':'Florence, Venice, Rome, Tuscany, Pazzi conspiracy '
   '1478, Borgia, Leonardo, Machiavelli, florins',
   'game':'Ezio Auditore, Apple of Eden, Vatican vault, '
   'hidden blade, villa ladder'},
 'constantinople':{'game':'AC Revelations','status':'built',
   'rooms':[133,131],
   'real':'Constantinople 1511, Bosphorus, Golden Horn, Galata, '
   'Grand Bazaar, Bayezid II succession, Cappadocia Derinkuyu, akce',
   'game':'Ezio, Yusuf, Sofia, hookblade and ziplines, Masyaf '
   'keys, Apple and Isu library'},
 'colonial-america':{'game':'AC3','status':'built',
   'rooms':[135,133],
   'real':'Boston, New York, Lexington and Concord 1775, '
   'Washington, Franklin, Kanienkeha:ka country, pounds',
   'game':'Connor, Haytham, Achilles, homestead ladder, '
   'Aquila, Isu Grand Temple'},
 'rogue-north-atlantic':{'game':'AC Rogue','status':'planned',
   'rooms':[130,108],'real':'Seven Years War, North Atlantic, ice',
   'game':'Shay, precursor sites'},
 'unity-paris':{'game':'AC Unity','status':'planned','rooms':[95,129],
   'real':'Paris, Revolution 1789','game':'Arno, cafe path'},
 'syndicate-london':{'game':'AC Syndicate','status':'planned',
   'rooms':[133,127],'real':'Victorian London, Thames, industry',
   'game':'Frye twins, gang territory, train hideout'},
 'mirage-baghdad':{'game':'AC Mirage','status':'planned',
   'rooms':[132,131],'real':'Abbasid Baghdad 861',
   'game':'Basim youth tied to Valhalla Loki, Isu'},
 'shadows-japan':{'game':'AC Shadows','status':'planned',
   'rooms':[135,128],'real':'Sengoku Japan 1579, Yasuke a real man',
   'game':'Naoe invented, Yasuke story shaped, hideout path'},
}
# Routes between built environments: (room_a, room_b, name, days).
# House days, marked: the Atlantic crossing is weeks in truth.
ROUTES=[
 (108,95,'the long Atlantic crossing — Caribbean to England, '
         'weeks in truth, house days here',4),
 (133,129,'the landing road — Nassau shore to the settlement fields',1),
 (116,135,'the timber road — island cove to hunting forest',2),
 (127,128,'jungle water — swamp to rainforest',1),
 (130,108,'fjord sailing — Norway mountain to the paper sea',3),
 (131,133,'cenote to bank — cave river out to the shore',1),
 (129,135,'field to forest — settlement to hunting ground',1),
 (95,129,'chart to ground — old stories hub to Mercian fields',1),
 (129,132,'the westward trail — Heartlands plains to New Austin desert',3),
 (127,129,'bayou to plains — Lemoyne water to New Hanover grass',2),
 (130,129,'mountain pass down — Ambarino snow to the Heartlands',2),
 (132,133,'the Nile road — Siwa caravan track down to the '
         'riverbank and Alexandria harbor',2),
 (108,133,'the Mediterranean crossing — Alexandria out to the '
         'paper sea chart, weeks in truth, house days here',3),
 (116,133,'the Aegean crossing — Kephallonia and Delos island-'
         'hopping to Piraeus and the Attic shore',2),
 (133,134,'the Thera run — Piraeus south to the caldera ring, '
         'black cliffs and sulfur',2),
 (116,134,'island to caldera — Delos down the chain to Thera, '
         'meltemi permitting',2),
 (132,131,'the Masyaf road — desert hill country down to the '
         'cisterns and under-roads below the cities',2),
 (132,133,'the Acre road — Kingdom roads down to Acre harbor '
         'on the shore, siege country 1191',2),
 (129,133,'the Via Cassia — Tuscan hills down to Rome and the '
         'Venice lagoon road, cypress and courier dust',2),
 (133,108,'the Venetian galley run — lagoon out to the paper '
         'sea chart, weeks in truth, house days here',3),
 (133,131,'the Anatolian road — Bosphorus shore inland to '
         'Cappadocia cave country, caravan dust and fairy chimneys',3),
 (131,132,'the Cappadocia to Holy Land road — underground cities '
         'down to Masyaf hill country, succession letters in the saddlebags',3),
 (135,133,'the post road — frontier forest and Kanienkeha:ka '
         'country down to Boston and New York harbors, '
         'courier dust and muster fields',2),
 (133,108,'the Atlantic crossing — Boston harbor out to the '
         'paper sea chart, weeks in truth, house days here',4),
]
CREWS=['Grindoz','Demoz']
BUILT_ROOMS=sorted({r for reg in REGIONS.values()
                    if reg['status']=='built' for r in reg['rooms']})

def paint_hub():
    st=json.load(open(STATE))
    rooms=list(st['small_rooms'].items())
    name,room=rooms[95-1]
    room['ac_world_setting']={
        'added':'2026-12-20','from':'Robb',
        'words':'Yes we will connect the whole layout of a world '
                'for them throughout the house and its environments '
                'using all the ac games layouts an things that '
                'happen in those games..',
        'setting':'the connected world chart: every AC layout '
          'mapped to house environments, built regions inked '
          'solid — Black Flag Caribbean in the water rooms, '
          'Valhalla Norway/England in the land rooms, RDR2 old '
          'west across grassland, bayou, snow and desert, '
          'Origins Egypt built Dec 21 in the desert and on the '
          'Nile shore, Odyssey Greece built Dec 22 in the island, '
          'on the shore and in the volcanic caldera, AC1 Holy '
          'Land built Dec 23 in the desert and the cave '
          'under-roads, Leap of Faith points marked, AC2 Italy '
          'built Dec 24 in Tuscany and on the Venice shore, '
          'Revelations Constantinople built Dec 25 on the '
          'Bosphorus shore and in Cappadocia cave dark, AC3 '
          'colonial America built Dec 26 in the frontier '
          'forest and on the Boston harbor shore — '
          'planned regions faint until built: North Atlantic, '
          'Paris, London, Baghdad, Japan. Routes drawn between built environments; '
          'crews travel them, days on the road, nothing '
          'teleports. Isu marked game on every coast. Plan in '
          'ac-world-plan.md.'}
    house_io.atomic_write_json(STATE,st)

def main():
    paint_hub()
    today=datetime.now(TZ).strftime('%Y-%m-%d')
    st={'crew_at':{'Grindoz':133,'Demoz':129},'traveling':{},
        'last_round':None,'rounds':0,'arrivals':[]}
    if os.path.exists(OWN):
        old=json.load(open(OWN)); st.update(old)
    if st.get('last_round')==today:
        print('ac-world already ran today',today); return
    rng=random.Random(); events=[]
    for crew in CREWS:
        trip=st['traveling'].get(crew)
        if trip:
            trip['days_left']-=1
            if trip['days_left']<=0:
                st['crew_at'][crew]=trip['to']
                events.append(f"{crew} arrived room {trip['to']} by "
                              f"{trip['route']}")
                st['arrivals'].append({'crew':crew,'room':trip['to'],
                                       'date':today})
                del st['traveling'][crew]
            else:
                events.append(f"{crew} on the road — {trip['route']}, "
                              f"{trip['days_left']} day(s) out")
            continue
        here=st['crew_at'][crew]
        options=[r for r in ROUTES if here in (r[0],r[1])]
        if not options:
            events.append(f"{crew} at room {here}, no route out yet")
            continue
        a,b,name,days=rng.choice(options)
        dest=b if a==here else a
        if days<=1:
            st['crew_at'][crew]=dest
            events.append(f"{crew} traveled {name} — room {here} "
                          f"to room {dest}")
            st['arrivals'].append({'crew':crew,'room':dest,'date':today})
        else:
            st['traveling'][crew]={'from':here,'to':dest,'route':name,
                                   'days_left':days-1}
            events.append(f"{crew} set out room {here} to room "
                          f"{dest} by {name} ({days} days)")
    st['last_round']=today; st['rounds']=st.get('rounds',0)+1
    st['regions']=REGIONS
    st['routes']=[{'a':a,'b':b,'name':n,'days':d} for a,b,n,d in ROUTES]
    house_io.atomic_write_json(OWN,st)
    house_io.append_jsonl(LOG,{'time':datetime.now(timezone.utc).isoformat(),
        'date':today,'round':st['rounds'],'events':events,
        'crew_at':st['crew_at'],'traveling':st['traveling']})
    for e in events: print(e)

if __name__=='__main__': main()
