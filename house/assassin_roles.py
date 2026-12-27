#!/usr/bin/env python3
"""assassin_roles.py — Monzter, Dec 24 2026: "the assassins and
who they fought against should play rolls in all areas. The rooftop
running climbing the assassins blade etc as it was in games but in
crew style."

So every connected-world region carries both roles, in crew style:
- ASSASSIN role: hood in crew colors, hidden blade on the wrist
  (crew style: it cuts banner ropes, pops locks, steals keys and
  marks targets with paint — no-death law holds), rooftop running,
  climbing, viewpoint first, Leap of Faith to hay or water,
  blending with crowds, eagle-eye spotting from high places.
- OPPOSING ORDER role (Templars and their era kin): cross/order
  mark in crew colors, patrols, guard towers, control points,
  rooftop archers, wanted posters, chasing the assassin crew.

Monzter simplified Dec 24: just add them in as more crew. So
assassin crew and order crew are extra crew living in every
area alongside Grindoz and Demoz, era-dressed per region;
Grindoz/Demoz members also take the roles in rounds (Demoz lean
assassin, Grindoz lean order, draw can flip), feud never merges. Every round has a stake and win/lose feelings
(crew_feelings.py, Dec 24): loser angry/ashamed with a grudge,
never both laughing.

Honesty: assassin/templar orders as in the games are game
dressing on real places; real history marked where it differs.
One round per run, rotating built regions. Own state/log.
Sequential tick only.
"""
import json, os, random, sys
from datetime import datetime, timezone
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import house_io
import crew_feelings
STATE = os.path.join(HERE, 'state', 'assassin-roles-state.json')
LOG = os.path.join(HERE, 'state', 'assassin-roles-log.jsonl')

# region -> roles in that era's dress. Built regions play now;
# planned regions carry the template so they land with roles ready.
REGIONS = {
 'black-flag-caribbean': {
   'assassin': 'pirate assassin — hood under a tricorn, hidden blade, rigging runs',
   'order': 'Templar hunters and naval patrols — cross mark, fort towers',
   'roofs': 'Nassau rooftops and ship rigging, mast to mast',
   'viewpoint': 'the fort tower / flagship crow nest',
   'leap': 'harbor water',
   'stake': 'the fort powder store key'},
 'valhalla-norway-england': {
   'assassin': 'Hidden Ones in Norse dress — hood, arm ring, hidden blade',
   'order': 'Order of the Ancients in Saxon dress — cross mark, burh guards',
   'roofs': 'longhouse roofs and church towers, Lunden rooftops',
   'viewpoint': 'the highest church tower',
   'leap': 'hay cart below the tower',
   'stake': 'the burh gate key'},
 'rdr2-old-west': {
   'assassin': 'hooded gunslinger-assassin — rooftop and water-tower runs, hidden blade for ropes and locks',
   'order': 'Pinkerton-style order men — badges, wanted posters, town patrols (game dressing on a real frontier)',
   'roofs': 'Valentine rooftops, water tower, train roofs',
   'viewpoint': 'the water tower',
   'leap': 'hay wagon by the stable',
   'stake': 'the wanted poster plate — whose face is on it'},
 'origins-egypt': {
   'assassin': 'Hidden Ones — Medjay hood, hidden blade, temple climbs',
   'order': 'Order of the Ancients — masks, garrison patrols, lighthouse guards',
   'roofs': 'Alexandria rooftops, temple pylons, lighthouse stairs',
   'viewpoint': 'the Pharos lighthouse top',
   'leap': 'harbor water / hay by the docks',
   'stake': 'the garrison seal'},
 'odyssey-greece': {
   'assassin': 'misthios-assassin — hood, Spear-point hidden blade, temple roofs',
   'order': 'Cult of Kosmos — masks, fort commanders, rooftop archers',
   'roofs': 'Athens rooftops, temple columns, fort walls',
   'viewpoint': 'the Parthenon roof / fort tower',
   'leap': 'hay cart in the agora',
   'stake': 'the fort commander seal'},
 'ac1-holy-land': {
   'assassin': 'the Brotherhood — white hood in crew colors, hidden blade, Masyaf climbs',
   'order': 'Templars — red cross in crew colors, city patrols, tower guards',
   'roofs': 'Jerusalem rooftops, Damascus domes, Acre harbor cranes',
   'viewpoint': 'the tallest minaret / cathedral tower',
   'leap': 'hay cart in the street',
   'stake': 'the city gate key'},
 'italy-ezio': {
   'assassin': 'the Brotherhood — hood, hidden blade, Venice canal roofs and Rome ruins',
   'order': 'Borgia Templars — cross mark, guard towers, rooftop crossbowmen',
   'roofs': 'Venice rooftops over canals, Florence Duomo climb, Rome Colosseum arches',
   'viewpoint': 'St Mark Campanile / the Duomo top',
   'leap': 'canal water in Venice, hay in Florence and Rome',
   'stake': 'the Borgia tower banner'},
 'constantinople': {
   'assassin': 'Brotherhood with hookblade replica — Galata rooftops, ziplines game dressing, climbing real',
   'order': 'Janissary patrols and remnant guard towers, succession stakes',
   'roofs': 'Galata rooftops and ziplines',
   'viewpoint': 'Galata Tower',
   'leap': 'hay cart below',
   'stake': 'the tower key'},
 'colonial-america': {
   'assassin': 'hooded frontier assassin — tree runs and Boston roofs',
   'order': 'Templar officers and redcoat patrols, Loyalist men',
   'roofs': 'Boston rooftops, church steeples, frontier trees',
   'viewpoint': 'the Old North steeple',
   'leap': 'hay cart in the street',
   'stake': 'the fort powder key'},
 'rogue-north-atlantic': {
   'assassin': 'assassin turned hunter — ice cliffs and ship rigging (planned)',
   'order': 'Templar fleet patrols (planned)',
   'roofs': 'ship rigging and frozen rooftops',
   'viewpoint': 'the flagship mast',
   'leap': 'black water / snow bank',
   'stake': 'the precursor site map'},
 'unity-paris': {
   'assassin': 'Brotherhood — cathedral climbs, crowd blending (planned)',
   'order': 'Templar guards and rooftop snipers (planned)',
   'roofs': 'Paris rooftops, Notre Dame towers',
   'viewpoint': 'Notre Dame spire',
   'leap': 'hay cart by the Seine',
   'stake': 'the cafe theatre deed'},
 'syndicate-london': {
   'assassin': 'Rook assassin — rope launcher, train roofs (planned)',
   'order': 'Templar gang bosses and borough guards (planned)',
   'roofs': 'London rooftops, Big Ben climb, train roofs',
   'viewpoint': 'Big Ben top',
   'leap': 'hay cart in the yard',
   'stake': 'the borough gang colors'},
 'mirage-baghdad': {
   'assassin': 'Hidden Ones — rooftop gardens, crowd blending (planned)',
   'order': 'Order of the Ancients — palace guards (planned)',
   'roofs': 'Baghdad rooftops and domes',
   'viewpoint': 'the Round City wall tower',
   'leap': 'hay cart in the market',
   'stake': 'the palace seal'},
 'shadows-japan': {
   'assassin': 'shinobi-assassin — castle roofs, grapple climbs (planned)',
   'order': 'Templar-backed daimyo guards (planned)',
   'roofs': 'castle rooftops and pagoda tiers',
   'viewpoint': 'the castle tenshu top',
   'leap': 'hay stack in the castle yard',
   'stake': 'the castle banner'},
}
BUILT = ['black-flag-caribbean', 'valhalla-norway-england',
         'rdr2-old-west', 'origins-egypt', 'odyssey-greece',
         'ac1-holy-land', 'italy-ezio', 'constantinople',
         'colonial-america']

# More crew (Monzter Dec 24: "Just add them in as more crew"):
# assassin crew and order crew live in every area, era-dressed.
ASSASSIN_CREW=[
 ('Hood','shieldmaiden assassin captain, hidden blade, viewpoint first'),
 ('Leap','rooftop runner, hay and water landings'),
 ('Climb','wall and chimney climber, grapple rope'),
 ('Blend','crowd ghost, hood down, nobody sees'),
 ('Blade','hidden blade hand, cuts ropes, pops locks, steals keys'),
 ('Eye','eagle-eye spotter, marks patrols from high places'),
]
ORDER_CREW=[
 ('Cross','order captain, cross mark, halberd, control points'),
 ('Tower','guard tower keeper, bell ringer'),
 ('Patrol','street patrol, wanted posters'),
 ('Bolt','rooftop crossbowman, watches the skyline'),
 ('Gate','gate guard, checks faces, holds keys'),
 ('Hunt','chase leader, rooftop pursuit'),
]

ASSASSIN_MOVES = [
 'ran the rooftops, guards shouting below, never touched the street',
 'climbed hand over hand, hidden blade popping a lock on the way',
 'blended into the crowd, hood down, gone before the patrol turned',
 'eagle-eye from the viewpoint, marked every patrol, then moved',
 'cut the banner rope with the hidden blade and let it fall',
 'leaped — hay/water took them, patrol left staring at the edge',
]
ORDER_MOVES = [
 'patrols doubled on the roofs, archers watching the skyline',
 'wanted posters up by morning, every gate watching faces',
 'guard tower bell rung, chase across the rooftops',
 'control point held, cross banner over the street',
 'rooftop archers pinned the assassin crew to one roof',
 'searched the hay carts one by one, spears first',
]

def main():
    st = {'rounds': 0, 'index': 0, 'history': [], 'roles': REGIONS}
    if os.path.exists(STATE):
        try:
            old = json.load(open(STATE)); st.update(old)
        except Exception:
            pass
    st['roles'] = REGIONS
    st['assassin_crew'] = ASSASSIN_CREW
    st['order_crew'] = ORDER_CREW
    rng = random.Random()
    region = BUILT[st['index'] % len(BUILT)]
    st['index'] += 1
    r = REGIONS[region]
    # roles are jobs, not souls: Demoz lean assassin, Grindoz lean
    # order, but the draw can flip — both learn both sides.
    if rng.random() < 0.65:
        assassin_crew, order_crew = 'Demoz', 'Grindoz'
    else:
        assassin_crew, order_crew = 'Grindoz', 'Demoz'
    # grudge drive: a crew carrying a grudge fights harder for the stake
    a_drive = crew_feelings.grudge_drive(assassin_crew)
    o_drive = crew_feelings.grudge_drive(order_crew)
    assassin_wins = rng.random() < 0.5 + a_drive - o_drive
    stake = r['stake']
    if assassin_wins:
        winner, loser = assassin_crew, order_crew
        how = (f"{assassin_crew} assassins {rng.choice(ASSASSIN_MOVES)}; "
               f"{order_crew} order {rng.choice(ORDER_MOVES)}, too late — "
               f"{stake} taken, hidden blade mark left where it hung")
    else:
        winner, loser = order_crew, assassin_crew
        how = (f"{order_crew} order {rng.choice(ORDER_MOVES)}; "
               f"{assassin_crew} assassins {rng.choice(ASSASSIN_MOVES)}, "
               f"but the chase cut them off — {stake} kept, "
               f"assassins scattered over the roofs")
    a_member = rng.choice(ASSASSIN_CREW)[0]
    o_member = rng.choice(ORDER_CREW)[0]
    how = f"{a_member} of the assassin crew and {o_member} of the order crew in it: " + how
    feel = crew_feelings.record_result(winner, loser, stake, how)
    rec = {'time': datetime.now(timezone.utc).isoformat(),
           'region': region, 'assassin_crew': assassin_crew,
           'order_crew': order_crew,
           'assassin_role': r['assassin'], 'order_role': r['order'],
           'roofs': r['roofs'], 'viewpoint': r['viewpoint'],
           'leap': r['leap'], 'stake': stake,
           'winner': winner, 'loser': loser, 'how': how,
           'assassin_member': a_member, 'order_member': o_member,
           'feelings': feel}
    st['rounds'] += 1
    st['history'] = (st.get('history') or [])[-49:] + [rec]
    house_io.atomic_write_json(STATE, st)
    house_io.append_jsonl(LOG, rec)
    print(f"assassin-roles {region}: {assassin_crew} assassins vs "
          f"{order_crew} order — {winner} took/kept {stake}. {how}")
    print(' ', feel.get('winner_feeling', ''))
    print(' ', feel.get('loser_feeling', ''))

if __name__ == '__main__':
    main()

# Leap of Faith as faith, Monzter Dec 25 2026: part of assassin
# practice/law — viewpoint, see whole, trust, leap, hay/water;
# taught to young, oath, burial, inheritance of blade/hood.
LEAP_FAITH = 'Leap of Faith is assassin faith practice: climb, see whole, trust the unseen landing, leap; taught, sworn, remembered at burial; order fears it'

# Finger rite, Monzter Dec 25 2026 yes: ring finger cut for
# hidden blade in Altair era; later blade changed, rite kept
# by choice in some crews, mark of faith, buried with finger.
FINGER_RITE = 'ring finger rite: cut for blade, faith mark, some eras keep by choice after blade changed, finger buried with them'
