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
    'prize crew: sail the taken ship home, split the take fair']},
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
    'dead men tell no tales — but scarred hulls tell plenty']},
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
            events.append({'event':'flagship taken','winner':winner,'loser':loser,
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
            if rng.random()<0.4:
                st['claims'][FLEET[-1]]=raider
                events.append({'event':'flagship retaken','winner':raider,'loser':holder,
                  'how':f"{raider} raid: {tactic}, {gear}; flagship changes hands, scars both sides"})
            else:
                events.append({'event':'raid repelled','raider':raider,'holder':holder,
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
