#!/usr/bin/env python3
"""war_doctrine.py — Robb, Dec 15 2026: the crews' brains were built
from Disney and Star Wars battles, not military ones — that's why no
naval battle. Combine real war tactics (army, navy, marines, special
forces, air force) with futuristic ideas, battle equipment, machines.

Each crew gets a doctrine: real branch tactics translated to house
scale, plus one futuristic twist of their own. The fleet gets claimed
by doctrine, not by script: whoever's tactics fit a ship takes it,
contested ships get fought over with firecracker ordnance (locked
Dec 14: loud, bright, scars, nothing sinks or dies).

Own state/log. Reads state.json, never writes it. Sequential tick.
"""
import json, os, random, sys
from datetime import datetime, timezone
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import house_io
import crew_feelings
STATE=os.path.join(HERE,'state','war-doctrine-state.json')
LOG=os.path.join(HERE,'state','war-doctrine-log.jsonl')

DOCTRINE={
 'Grindoz':{
  'branches':['army engineers','navy','air force'],
  'tactics':['recon before building','fortify the bank first',
    'combined arms: air spots, ground builds, water carries',
    'logistics wins: supply line before advance',
    'hold the high ground, build the road to it'],
  'future':['drone scouts with lantern eyes','self-building bridge sections',
    'magnetic grapple cranes','swarm repair bots'],
  'old_war':['shield wall across the deck','fortified camp before battle',
    'siege engines on the carrier deck','causeway of lashed hulls',
    'moat and palisade on the landmass','horn signals, banner commands'],
  'pirate':['convoy escort: guard the supply boats, get paid in salvage',
    'letter of marque: licensed raiding, rules and shares',
    'treasure map discipline: bury the spare parts, mark the spot',
    'articles of agreement: crew votes, captain serves',
    'prize crew: sail the taken ship home, split the take fair',
    'hold nerve against the smoking beard: count shells, not fuses']},
 'Demoz':{
  'branches':['marines','special forces','navy raiders'],
  'tactics':['amphibious landing: beach fast, demo faster',
    'hit and run, never hold ground',
    'sabotage the supply line, not the fort',
    'night raid, small team, one target',
    'boarding action: take the ship, not sink it'],
  'future':['silent electric boarding skiffs','EMP firecrackers that only scare',
    'grapple-line launchers','decoy hologram crews'],
  'old_war':['viking boarding: oars out, shields over the rail',
    'berserker rush at the gangplank','fire arrows that only smoke',
    'night raid from the reed beds','take the banner, break their heart',
    'longship ramming run down the channel'],
  'pirate':['false flag until the last moment, then the black banner',
    'broadside to scare, grapples to board, take the cargo not the hull',
    'rum and ransom: hold the gear, trade it back for parts',
    'smuggler runs through the reed channels at night',
    'no prey no pay: only raid when the take is worth it',
    'dead men tell no tales — but scarred hulls tell plenty',
    'Blackbeard blockade: fuses in the beard, fear first, medicine '
    'chest not gold, board only if the name fails']},
}
FLEET=['little battleship, grey hull','little battleship, black hull',
 'missile submarine, long and low','missile submarine, short and fat',
 'aircraft carrier, flat deck','aircraft carrier, angled deck',
 'flagship — biggest hull, banner mast']
# which doctrine fits which hull
FIT={'Grindoz':['carrier','battleship, grey'],'Demoz':['submarine','battleship, black']}
# Robb, Dec 15 2026: ammo doesn't fall out of thin air — no stock, no war.
# A broadside needs 3 firecracker shells a side in the tribes' real stock
# (war_supplies.py). Low magazines call the battle off until the crews
# make, steal, or trade their way back up.
SIDES={'Grindoz':['Bannerhold Clan','Convoy Wardens','Engineer Corps','Sky Lantern Wing'],
       'Demoz':['Longship Kin','Black Banner Free Company','Night Raiders','Deepwater Clan']}
def shells_by_side():
    path=os.path.join(HERE,'state','war-supplies-state.json')
    if not os.path.exists(path): return None
    stock=json.load(open(path)).get('stock',{})
    return {crew:sum(stock.get(t,{}).get('firecracker shells',0) for t in tribes)
            for crew,tribes in SIDES.items()}

# Robb, Dec 20 2026 evening, on Blackbeard (Edward Teach, fuses smoking
# in his beard, fear as weapon): "That would be a great war to redo in
# or Crews war." Named scenarios the crews re-fight in rotation, one per
# war run. Ordnance law unchanged: firecracker damage, scars, nothing
# sinks or dies; shells are made, stolen, or traded, never from thin air.
# Robb, Dec 20 2026 evening: "Study the map for blackflag and put it
# in the rooms with water it .ake for great setting" — the crews' sea
# war now sails the Black Flag Caribbean chart (black_flag_chart.py):
# real ports real, game invention labeled game. Water rooms carry it:
# paper sea 108 the chart, island 116 Great Inagua cove, swamp 127
# Florida mangrove, rainforest 128 Tulum, cave 131 Devil's Eye,
# shore 133 Nassau. Sea battles name their water from this chart.
SEA_CHART={
 'ports':['Nassau (pirate republic, real, fell 1718)',
   'Havana (Spanish treasure port, real)','Kingston/Port Royal '
   '(Jamaica, real)','Charles Towne (blockaded 1718, real, far '
   'north in truth)','Tulum (real Maya city, game hideout)',
   'Great Inagua (real island, game cove)','Florida/Dry Tortuga '
   '(real wreck water)'],
 'routes':['treasure route Havana -> Florida straits -> Spain',
   'pirate road Nassau <-> Eleuthera shallow banks',
   'Windward Passage door','Yucatan Channel current',
   'Jamaica run south water'],
 'rooms':{108:'paper sea — the chart itself',116:'island — Great '
   'Inagua cove',127:'swamp — Florida mangrove',128:'rainforest — '
   'Tulum jungle',131:'cave — Devil\'s Eye river',133:'shore — '
   'Nassau bank'},
 'weather':['fair wind','squall line','waterspout walking the '
   'bank','hurricane season blow','rogue wave — rare'],
 'sea_life':['dolphins bow-riding','sharks at the bank edge',
   'whale spout far off','turtles in the shallows'],
 'honesty':'Kenway, the Observatory, compressed distances — game. '
   'Ports, pardon, blockade, currents, reefs — real.'}
SCENARIOS=[
 {'name':'The Blackbeard Blockade — Charleston shape, 1718',
  'water':'Charles Towne harbor mouth, north edge of the chart '
    '(shore room 133 water)',
  'added':'2026-12-20','from':'Robb',
  'shape':'fear-first blockade: the flagship captain comes in at dusk '
    'with slow fuses smoking in beard and hat, black banner up, '
    'reputation doing the fighting before a shot',
  'objective':'a chest of medicine for the sick crews — not gold, '
    'not the hull, not glory',
  'rules':['fear first: prizes and the port surrender to the sight '
      'and the name, no battle, no shells spent, crew and cargo whole',
    'boarding only if fear fails: grapples and firecrackers, scars '
      'both sides, nothing sinks, nobody dies',
    'a broadside still needs 3 firecracker shells a side in real '
      'stock — low magazines call it off until the crews make, '
      'steal, or trade their way back up',
    'the medicine chest is the whole prize; take it and leave, '
      'the way Teach left Charleston']},
]

def run_scenario(st,rng,events):
    """One named scenario per war run, rotating. The Blackbeard role
    alternates crews — both learn fear as a weapon and nerve against it."""
    idx=st.get('scenario_index',0)
    sc=SCENARIOS[idx%len(SCENARIOS)]
    st['scenario_index']=idx+1
    runs=st.setdefault('scenario_runs',[])
    captain='Demoz' if len(runs)%2==0 else 'Grindoz'
    defender='Grindoz' if captain=='Demoz' else 'Demoz'
    # sea weather (Robb, Dec 20 2026: rogue waves, weather, sharks,
    # whales, dolphins) — honest odds: rogue wave rare, storms real
    wr=rng.random()
    if wr<0.03:
        weather='rogue wave'
    elif wr<0.13:
        weather='hurricane season blow'
    elif wr<0.25:
        weather='waterspout walking the bank'
    elif wr<0.45:
        weather='squall line'
    else:
        weather='fair wind'
    sea_life=rng.choice(SEA_CHART['sea_life'])
    if weather=='rogue wave':
        outcome=(f"one wave out of the pattern rolled down the "
          f"channel and threw spray over both decks; {captain} "
          f"blockade scattered to ride it out, {defender} port "
          f"kept the medicine chest — the sea does not take sides, "
          f"and nobody was sunk, only soaked and scarred")
        result='rogue wave — blockade scattered'
        rec={'scenario':sc['name'],'captain':captain,'defender':defender,
         'objective':sc['objective'],'result':result,'how':outcome,
         'weather':weather,'sea_life':sea_life,
         'date':datetime.now().astimezone().date().isoformat()}
        runs.append(rec)
        events.append({'event':'scenario','name':sc['name'],
                       'captain':captain,'result':result,'how':outcome,
                       'weather':weather,'sea_life':sea_life})
        return
    if weather in ('hurricane season blow','waterspout walking the bank'):
        outcome=(f"{weather}: sails down, both crews ran for lee "
          f"water, {sea_life} seen on the way in; blockade waits "
          f"for weather, the sick wait with it")
        result='called off — weather'
        rec={'scenario':sc['name'],'captain':captain,'defender':defender,
         'objective':sc['objective'],'result':result,'how':outcome,
         'weather':weather,'sea_life':sea_life,
         'date':datetime.now().astimezone().date().isoformat()}
        runs.append(rec)
        events.append({'event':'scenario','name':sc['name'],
                       'captain':captain,'result':result,'how':outcome,
                       'weather':weather,'sea_life':sea_life})
        return
    if rng.random()<0.7:
        outcome=(f"{captain} captain came in at dusk, fuses smoking, "
          f"black banner up; {defender} port read the name and handed "
          f"over the medicine chest without a shot — fear did the "
          f"fighting, no shells spent, nobody scarred")
        result='surrendered to fear'
    else:
        shells=shells_by_side()
        low=[c for c in (captain,defender)
             if shells is not None and shells[c]<3]
        if low:
            outcome=(f"{defender} held nerve and fear failed, but "
              f"{' and '.join(low)} too low on firecracker shells — "
              f"blockade called off until they make, steal, or trade "
              f"their way back up; the sick wait")
            result='called off — magazines low'
        else:
            st['battles']+=1
            if rng.random()<0.5:
                outcome=(f"{defender} held nerve; grapples over the rail, "
                  f"firecrackers in the smoke, {captain} boarded and "
                  f"took the medicine chest — scars both sides, "
                  f"nothing sunk, nobody dead")
                result='boarding — chest taken'
            else:
                outcome=(f"{defender} held nerve and the rail; "
                  f"{captain} driven off in firecracker smoke, "
                  f"flagship scarred, medicine chest kept — reputation "
                  f"is not armor")
                result='boarding repelled'
    # win/lose feeling (Monzter Dec 24): stake changes hands,
    # loser carries the grudge into the next fight
    feel={}
    if result in ('surrendered to fear','boarding — chest taken'):
        feel=crew_feelings.record_result(captain,defender,
              'the medicine chest',outcome)
    elif result=='boarding repelled':
        feel=crew_feelings.record_result(defender,captain,
              'the medicine chest and their name',outcome)
    else:
        feel={'winner_feeling':'nobody won this one',
              'loser_feeling':f"both crews frustrated, {captain} "
              f"turned away empty, the sick still waiting — "
              f"unfinished business, not a laugh"}
    rec={'scenario':sc['name'],'captain':captain,'defender':defender,
         'objective':sc['objective'],'result':result,'how':outcome,
         'weather':weather,'sea_life':sea_life,'feelings':feel,
         'date':datetime.now().astimezone().date().isoformat()}
    runs.append(rec)
    events.append({'event':'scenario','name':sc['name'],
                   'captain':captain,'result':result,'how':outcome,
                   'weather':weather,'sea_life':sea_life,
                   'feelings':feel})

def main():
    st={'claims':{},'battles':0,'doctrine':DOCTRINE}
    if os.path.exists(STATE):
        st=json.load(open(STATE))
    rng=random.Random()
    events=[]
    # claiming: unclaimed ships get taken by fitting doctrine;
    # the flagship is contested by both, always
    for ship in FLEET:
        if ship in st['claims']: continue
        if 'flagship' in ship:
            winner=rng.choice(['Grindoz','Demoz'])
            loser='Demoz' if winner=='Grindoz' else 'Grindoz'
            tactic=rng.choice(DOCTRINE[winner]['tactics'])
            gear=rng.choice(DOCTRINE[winner]['future'])
            st['claims'][ship]=winner; st['battles']+=1
            feel=crew_feelings.record_result(winner,loser,'the flagship')
            events.append({'event':'flagship taken','winner':winner,'loser':loser,
              'feelings':feel,
              'how':f"{winner} used {tactic}, with {gear}; firecracker broadside, "
                    f"{loser} driven off the landmass, flagship scarred, nobody sunk"})
        else:
            for crew in ('Grindoz','Demoz'):
                if any(k in ship for k in FIT[crew]):
                    st['claims'][ship]=crew
                    events.append({'event':'ship claimed','ship':ship,'crew':crew,
                      'doctrine':rng.choice(DOCTRINE[crew]['branches'])})
                    break
    # if all claimed and flagship held, the loser raids to take it back —
    # unless either side's magazines are too low for a broadside
    if len(st['claims'])==len(FLEET) and not events:
        holder=st['claims'][FLEET[-1]]
        raider='Demoz' if holder=='Grindoz' else 'Grindoz'
        shells=shells_by_side()
        low=[c for c in (raider,holder) if shells is not None and shells[c]<3]
        if low:
            events.append({'event':'raid called off — magazines low',
              'raider':raider,'holder':holder,
              'how':f"{' and '.join(low)} too low on firecracker shells "
                    f"({', '.join(f'{c} {shells[c]}' for c in low)}) — no broadside "
                    f"until they make, steal, or trade their way back up"})
        else:
            tactic=rng.choice(DOCTRINE[raider]['tactics'])
            gear=rng.choice(DOCTRINE[raider]['future'])
            st['battles']+=1
            if rng.random()<0.4+crew_feelings.grudge_drive(raider):
                st['claims'][FLEET[-1]]=raider
                feel=crew_feelings.record_result(raider,holder,'the flagship')
                events.append({'event':'flagship retaken','winner':raider,'loser':holder,
                  'feelings':feel,
                  'how':f"{raider} raid: {tactic}, {gear}; flagship changes hands, scars both sides"})
            else:
                feel=crew_feelings.record_result(holder,raider,'the flagship')
                events.append({'event':'raid repelled','raider':raider,'holder':holder,
                  'feelings':feel,
                  'how':f"{raider} tried {tactic} with {gear}; {holder} held the flagship, "
                        f"firecrackers over black water"})
    # pirate purpose drives raids: plunder and freedom, no master
    why=st.setdefault('why_wars_happen',[
      'land and water: who holds the good ground and the crossings',
      'resources: parts, tools, food, the stuff building needs',
      'revenge: a taking answered with a taking, Patch and the crowbar',
      'honor and banner: whose flag flies over the flagship',
      'fear: strike first because the other crew is growing',
      'freedom: no master, no tax, no one telling the crew what to build',
      'belief: whose way of living is the right way',
      'a leader wants a name that outlives him'])
    purpose=st.setdefault('pirate_purpose',
      'plunder for parts, freedom from any master, shares split fair, '
      'captain chosen by the crew — that is why pirates did it')
    # named scenarios in rotation, one per war run (Robb, Dec 20 2026)
    st['scenarios']=SCENARIOS
    st['sea_chart']=SEA_CHART
    run_scenario(st,rng,events)
    # minds building from the crossing: old tactic + future gear = new machine
    inventions=st.setdefault('inventions',[])
    crew=rng.choice(['Grindoz','Demoz'])
    old=rng.choice(DOCTRINE[crew]['old_war']); fut=rng.choice(DOCTRINE[crew]['future'])
    machine=f"{crew} built: {old} crossed with {fut}"
    if machine not in inventions:
        inventions.append(machine)
        events.append({'event':'invention','crew':crew,'machine':machine})
    st['doctrine']=DOCTRINE
    house_io.atomic_write_json(STATE,st)
    rec={'time':datetime.now(timezone.utc).isoformat(),'events':events,
         'claims':st['claims'],'battles':st['battles']}
    house_io.append_jsonl(LOG,rec)
    for e in events: print(e)
    print('claims:',st['claims'],'battles:',st['battles'])

if __name__=='__main__': main()

# Robb, Dec 17 2026: greatest Viking warriors men and women, pirate era,
# military eras — place some of that into the crews also.
WARRIOR_EXEMPLARS={
 'women':[
  ('Lagertha (Hladgerdr)','shieldmaiden of Saxo, Gesta Danorum c.1200; hair loose over shoulders, braver than a man; arrived with 120 ships to turn her ex-husbands battle; preferring to rule without a partner','counter-attack round the rear; rule your own deck'),
  ('Hervor','Hervarar saga; took up mans role young, raided in the woods dressed as a man, claimed cursed sword Tyrfing from her fathers grave','claim the weapon that is yours by blood; no asking leave'),
  ('Freydis Eiriksdottir','Saga of the Greenlanders; Leif Eriksons half-sister, fierce and ruthless in Vinland','stand when others run; shame drives the line forward'),
  ('Rusla / Inghen Ruaidh','Saxo; prowess exceeded the spirit of a woman; exiled, became marauding pirate Red Girl in Irish lore','exile makes a pirate captain; take to the water'),
  ('Birka warrior (Bj 581)','real grave, Birka Sweden; sword axe knife arrows shields two horses gaming board; DNA 2017 proved female, high rank','the gaming board: strategy is a weapon; rank is earned, kit is the same'),
  ('Visna, Hetha, Veborg','Gesta Danorum captains at legendary Bravellir','women captain companies, not mascots')],
 'men':[
  ('Ragnar Lodbrok','half legend, Paris 845 Reginheri the seed; epitome of Viking; sons avenged snake-pit death','name outlives the man; sons carry the war'),
  ('Ivar the Boneless','Great Heathen Army 865, took York; strategist, cruel, byname unexplained','win by mind and fear before blades'),
  ('Bjorn Ironside','raided Mediterranean, expanded Viking reach','go farther than the map'),
  ('Harald Hardrada','Varangian Guard Constantinople, king of Norway, died Stamford Bridge 1066 last great Viking','serve far, come home rich, take the throne; battle-fury ahead of his men'),
  ('Erik Bloodaxe','last Viking king of York, most famous Viking of them all','hold the hard town'),
  ('Egill Skallagrimsson','warrior-poet; fought and made verse about it','the deed and the song of the deed both count'),
  ('Cnut the Great','conquered England, North Sea empire','raiding becomes ruling; logistics and law')],
}
MILITARY_ERAS=[
 ('Viking Age 793-1066','longship, shield wall, axe and spear, raid and trade same voyage, winter camp, blood feud and weregild'),
 ('Pirate era 1650s-1730s','articles, elected captain, fair shares, false flag, boarding, prize crew, no prey no pay, careening, marooning'),
 ('Medieval','castle, siege, knight and levy, banner, ransom'),
 ('Age of sail navy','broadside line, signals, convoy, letter of marque'),
 ('Modern branches','army navy marines air force special forces, recon, logistics, combined arms'),
 ('Futuristic','drones, silent skiffs, grapple tech, decoys, swarm repair'),
]
# crew rule: shieldmaidens captain in both crews; exemplars studied, not copied as costumes
CREW_WARRIOR_RULE='Both crews carry shieldmaiden captains in the Lagertha/Hervor line and study the exemplars; eras layer: viking hull, pirate articles, modern branches, future kit.'
