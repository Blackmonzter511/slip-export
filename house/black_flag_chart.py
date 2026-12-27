#!/usr/bin/env python3
"""black_flag_chart.py — Robb, Dec 20 2026 evening: "Study the map for
blackflag and put it in the rooms with water it .ake for great setting"

The Assassin's Creed IV: Black Flag Caribbean, studied and painted into
the house water rooms as setting. Honesty kept plain, same as the
Valhalla/Black Flag checks that evening: real ports are real, game
invention is labeled game. Edward Kenway never existed; the Observatory
is Isu fiction; the sea under them is the real Caribbean of 1715-1722.

The game map: 11 fort zones (12 sea regions counting Principe), three
city hubs — Havana west, Nassau north-central, Kingston east — Great
Inagua as home cove, 11 naval forts, 7 underwater wreck dives, dozens
of islands/caves/ruins between. Distances are compressed for play; the
real Caribbean is far bigger and Charles Towne (Charleston) sits far
north of the game's edge.

Idempotent: writes each water room's `black_flag_setting` into
state.json (sequential, atomic) and its own state/log. Original room
text untouched — setting is a chart hung in the room, not a rewrite.
"""
import json, os, sys
from datetime import datetime, timezone
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import house_io
STATE=os.path.join(HERE,'state','state.json')
OWN=os.path.join(HERE,'state','black-flag-chart-state.json')
LOG=os.path.join(HERE,'state','black-flag-chart-log.jsonl')

# The chart as studied. status: real / game / mixed, kept honest.
CHART={
 'ports':[
  {'name':'Nassau, New Providence (Bahamas)','status':'real',
   'note':'pirate republic in practice c.1713-1718; fell to Woodes '
     'Rogers, the king\'s pardon and the gallows, 1718. Game hub, '
     'north-central.'},
  {'name':'Havana, Cuba','status':'real',
   'note':'Spanish treasure-fleet port, real and rich; game hub, west. '
     'The fleet route ran Havana through the Florida straits to Spain.'},
  {'name':'Kingston / Port Royal, Jamaica','status':'real',
   'note':'Port Royal was the wickedest city, sunk by quake 1692; '
     'Kingston grew after. Game hub, east.'},
  {'name':'Charles Towne (Charleston)','status':'real',
   'note':'Blackbeard blockaded it a week in May 1718 for a chest of '
     'medicine. Far north of the game map\'s edge in truth; the game '
     'pulls it close.'},
  {'name':'Tulum, Yucatan','status':'mixed',
   'note':'real Maya walled city on the coast, old before pirates; '
     'the Assassin hideout there is game invention.'},
  {'name':'Great Inagua, Bahamas','status':'mixed',
   'note':'real island; Kenway\'s cove, manor and fleet base on it '
     'are game invention.'},
  {'name':'Florida coast / Dry Tortuga','status':'real',
   'note':'Spanish Florida, mangrove swamp, wrecks on the reefs; '
     'treasure fleet water.'},
  {'name':'Principe','status':'mixed',
   'note':'real island off Africa; in the game it sits at the map\'s '
     'far south as if Caribbean — game geography, not real.'}],
 'routes':[
  'treasure route: Havana -> Florida straits -> Azores -> Spain, '
    'silver and gold under guard; pirates waited on the edges',
  'pirate road: Nassau <-> Eleuthera <-> Cat Island, shallow banks '
    'big warships could not cross — the republic\'s moat',
  'Windward Passage: between Cuba and Hispaniola, the door between '
    'Atlantic and Caribbean; forts watch it in game and in truth',
  'Yucatan Channel: between Cuba and Yucatan, current running north '
    'into the Gulf Stream — a river in the sea',
  'Jamaica run: Kingston <-> Navassa <-> Ile a Vache, south water, '
    'hurricane ground'],
 'forts':'11 naval forts in the game, one per zone — Dry Tortuga, '
   'Eleuthera, Gibara, Punta Guarico, Cabo de Cruz, Castillo de Jagua, '
   'Conttoyor, Chinchorro, Serranilla, Charlotte, Navassa. Real '
   'fortresses guarded these waters (Havana, San Juan, Cartagena), '
   'but no lone pirate took eleven forts; that is game.',
 'wrecks':'7 underwater wreck dives in the game — San Ignacio, '
   'Antocha, La Concepcion, Devil\'s Eye Caverns, the Black Trench, '
   'Kabah Ruins and one more. Real treasure wrecks dot these reefs '
   '(the 1715 fleet off Florida above all); diving-bell treasure '
   'hunting by one man is game.',
 'sea_life':[
  'dolphins bow-riding in the channels and off the cove — they '
    'come to the ship, nobody summons them',
  'sharks at wrecks and bank edges, dusk patrol; blood and chum '
    'draw them, a quiet hull mostly does not',
  'whales in the deep water off the Windward Passage and the '
    'Atlantic side — spouts on the horizon, too big to hunt from '
    'a brig, watched not chased',
  'turtles in the shallows, rays in tide pools, pelicans and '
    'gulls over bait fish, alligators in the Florida swamp'],
 'hazards':[
  'hurricane season June-November: the whole chart can close, '
    'sails down, run for a lee shore or ride it out',
  'waterspouts on the warm banks — a funnel walking the water, '
    'steer wide',
  'rogue wave: rare, one wave out of the pattern where current '
    'runs against wind (Yucatan Channel, Windward Passage); '
    'respected, never routine',
  'reefs and shallow banks: the same shallows that stop warships '
    'tear a careless hull; charts and a lead line, or scars',
  'squalls: black line on the horizon, wind in minutes, gone in '
    'an hour'],
 'invention':'Edward Kenway, the Observatory, Assassins vs Templars '
   'running the Caribbean, compressed distances, Principe in the '
   'Caribbean — game. The ports, the pardon, the blockade, the '
   'currents and the reefs — real.',
}

# room number -> setting painted in. Water rooms only; original text kept.
SETTINGS={
 108:{'room':'paper sea','setting':'the chart room: the whole Black '
   'Flag Caribbean drawn across the paper waves — Nassau north, '
   'Havana west, Kingston east, Tulum and the Yucatan Channel '
   'southwest, Florida and the treasure route along the top, forts '
   'marked as little towers, wrecks as crosses under blue paper. '
   'Real ports inked solid, game places inked hollow, so the chart '
   'itself says which is which. Weather inked on the chart too: hurricane season June to November, waterspouts on the banks, rogue-wave crosses where current runs against wind — rare, and the chart says rare.'},
 116:{'room':'island room','setting':'Great Inagua shape: a home '
   'cove with a tide-line, the sea taking and returning things — '
   'real island, game base, labeled so. The BrainerZ keep their '
   'sand; the chart on the wall just names the water around it. Dolphins ride the bow wave coming into the cove, turtles in the shallows, pelicans on the posts.'},
 127:{'room':'swamp room','setting':'Florida mangrove swamp at the '
   'edge of the treasure route: black still water, cypress knees, '
   'mist, a wrecked hull somewhere out past the reeds (San Ignacio '
   'shape), medicine and salvage country. Smuggler channels run '
   'through it at night. Alligators in the black water, mosquito clouds, sharks out past the mangrove edge where the wreck lies — blood draws them, stillness does not.'},
 128:{'room':'rainforest room','setting':'Tulum jungle: dripping '
   'canopy over old Maya stone, warm rain inside, the sea audible '
   'past the trees. Real ruins, game hideout — the stone is older '
   'than any pirate and says so. Rain squalls roll in off the sea and drench the canopy; the reef offshore breaks white when weather turns.'},
 131:{'room':'cave room','setting':'Devil\'s Eye shape: limestone '
   'dark, a cold underground river running to a cenote mouth, '
   'crystals in the walls, echoes changed. Wreck-divers\' water — '
   'what sank above can be reached from below. Game cave, real '
   'cenotes. The underground river rises after storms above; blind cave fish in the dark water.'},
 133:{'room':'shore room','setting':'Nassau shore, Eleuthera side: '
   'sand and shingle, tide pools, salt wind, gull cries, the '
   'wrecked rowboat now flying a small black banner. Shallow bank '
   'water big ships cannot cross — the pirate republic\'s moat, '
   '1713-1718, real. Sharks patrol the bank edge at dusk, rays in the tide pools, gulls and pelicans working the shore; once in a great while a rogue wave throws spray over the whole bank — rare, named, respected.'},
}

def main():
    st=json.load(open(STATE))
    rooms=list(st['small_rooms'].items())
    applied=[]
    for num,info in SETTINGS.items():
        name,room=rooms[num-1]
        assert info['room'] in name, (num,name)
        room['black_flag_setting']={
            'added':'2026-12-20','from':'Robb',
            'words':'Study the map for blackflag and put it in the '
                    'rooms with water it .ake for great setting / '
                    'And rouge waves weather the sharks whales '
                    'dolphins etc etc',
            'setting':info['setting']}
        applied.append({'room_no':num,'room':info['room']})
    house_io.atomic_write_json(STATE,st)
    own={'chart':CHART,'rooms':applied,
         'updated':datetime.now(timezone.utc).isoformat()}
    house_io.atomic_write_json(OWN,own)
    house_io.append_jsonl(LOG,{'time':own['updated'],
        'event':'black flag chart painted into water rooms',
        'rooms':applied})
    for a in applied: print(a)
    print('chart ports:',len(CHART['ports']),'routes:',len(CHART['routes']))

if __name__=='__main__': main()
