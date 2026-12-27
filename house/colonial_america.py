#!/usr/bin/env python3
"""colonial_america.py — AC3 colonial America, built Dec 26 2026,
sixth region off Robb's Dec 20 queue (ac-world-plan.md):
"build them all.and there features".

Assassin's Creed III (2012), colonial America 1754-1783, painted
into the forest room (135: the frontier — Kanien'keha:ka country,
the Davenport-shaped homestead woods, deer trail; shares the
forest with Valhalla hunting ground and RDR2 Tall Trees), the
shore room (133: Boston and New York harbors; shares the shore
with Nassau, the Nile, Piraeus, Venice and the Bosphorus), chart
inked in the old stories room (95). Honesty law: Boston, New York,
Lexington and Concord (1775), Bunker Hill, the Boston Tea Party
(1773), Washington, Franklin, Samuel Adams, Paul Revere's ride —
real, game story shaped around them. The Kanien'keha:ka
(Mohawk), Wampanoag, Narragansett, Lenape and the Haudenosaunee
Confederacy are real nations, their own sides in the war, never
props. Connor / Ratonhnhake:ton, Haytham Kenway, Achilles
Davenport, the Davenport homestead, the Aquila, the Isu Grand
Temple and the key — game, Isu marked game. Slavery, land theft,
disease devastating Native nations, and the Salem witch trials
(1692, remembered) named plain, not glorified; victims resist
and escape. The pound was the real colonial coin of account,
Spanish pieces of eight real silver in every port. Leap of Faith
(Robb Dec 22) rides here: Old North steeple hay, Boston harbor
water, frontier leaf pile — game tradition, marked game, crews
choose, first leap named. Dec 24-25 living-world laws ride
whole: gods and religions of the place with nobody left out
(Native nations' own practices by invitation only, colonial
Christianity in its many keeping, Judaism, African diaspora
practice kept under cruelty, lost ways), Jesus as crew person,
practice chosen freely then kept by its own law, families and
generations, rulers and succession, burial grounds, dark side
living full life and leaving possible, makers and evil minds,
animals and living land small scale, weather and seasons its
own (nor'easter, harbor ice, maple run), live grow and die.
Feud law in era dress: Patriot militia men against Crown
redcoat and Loyalist men — Grindoz and Demoz wear the era's
sides, choose their own paths, never merged, never friends,
leap their own sides. Earned, not free. One round a day on
Robb's date; second run gates. Sequential tick, after
revelations_constantinople, before assassin_roles. Own
state/log.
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
OWN=os.path.join(HERE,'state','colonial-america-state.json')
LOG=os.path.join(HERE,'state','colonial-america-log.jsonl')

CHART={
 'places':[
  {'name':'Boston','status':'real',
   'note':'Old North Church steeple real, harbor real, tea '
     'dumped 1773 real, siege and Bunker Hill 1775 real. '
     'Rooftop routes and viewpoint hay are dressing.'},
  {'name':'New York','status':'real',
   'note':'harbor, Trinity Church, British occupation from '
     '1776 real; the Great Fire of 1776 real and argued over '
     'ever since. The game\'s underground tunnels are dressing.'},
  {'name':'Lexington and Concord','status':'real',
   'note':'April 19 1775, the shot heard round the world, '
     'Revere\'s ride real in outline. Who fired first is '
     'honestly not settled, and the chart says so.'},
  {'name':'the frontier — Kanien\'keha:ka country','status':'real',
   'note':'real nation, real longhouses, real council fires; '
     'the Haudenosaunee Confederacy older than the republic '
     'that copied pieces of it. The village as the game '
     'draws it is shaped; the people are not invented.'},
  {'name':'the Davenport homestead','status':'game',
   'note':'Achilles, the manor, the artisans who gather '
     'there — game. Real homesteads, sawmills, smiths and '
     'taverns stood all over New England; this one is the '
     'game\'s ladder, marked game.'},
  {'name':'the Isu Grand Temple','status':'game',
   'note':'the vault under the frontier, the key, the '
     'catastrophe the game promises — game, Isu marked game. '
     'No temple under New York, whatever the chart\'s hollow '
     'ink says.'}],
 'people':'Washington, Franklin, Samuel Adams, Paul Revere, '
   'Charles Lee — real people, game-shaped story. Connor / '
   'Ratonhnhake:ton, Haytham Kenway, Achilles Davenport, '
   'the Templar plot as shown — invented.',
 'invention':'Connor, homestead ladder, Aquila, rope dart, '
   'Grand Temple and Isu, eagle-vision, the Leap as a safe '
   'fall — game. Towns, pounds and pieces of eight, flintlocks, '
   'tomahawks, beaver trade, hay carts — real.',
}
# Living-world laws, Monzter Dec 24-25 2026, carried whole here.
LIVING={
 'religions':'Native nations\' own religions, specific and by '
   'invitation only — Kanien\'keha:ka, Wampanoag, Narragansett, '
   'Lenape, Haudenosaunee council ways, medicine people of '
   'their own nation; colonial Christianity in its many '
   'keeping (Congregational meeting houses, Anglican, '
   'Presbyterian, Baptist, Quaker plain speech, Catholic '
   'kept quiet under suspicion); Judaism in the port towns '
   '(Sabbath, kosher, Torah); African diaspora practice kept '
   'alive under slavery\'s cruelty, named plain; heathen, '
   'pagan, witch, druid, monk, shaman, Satanist crew keeping '
   'their own law; Salem 1692 remembered as real harm, '
   'witch-trial stirrers named evil; lost ways kept — '
   'nobody left out, none trimmed',
 'jesus_crew':'Jesus crew person among the crew, Mary, apostles, '
   'angels and saints of the place — teacher and healer, bread '
   'shared, gift for gift',
 'practice_law':'each crew person chooses their own practice '
   'freely — Native practice by invitation of that nation '
   'only, Christian, Jew, heathen, pagan, witch, druid, monk, '
   'shaman, Satanist, seeker choosing slowly — then the '
   'practice fits its own laws: Sabbath rest kept, meeting-'
   'house keeping kept, council protocol kept, blót gift for '
   'gift; no costume, no trimming; choices can change over '
   'a life',
 'rulers':'George III across the sea, royal governors, the '
   'Continental Congress, Washington over the army; sachems '
   'and clan mothers and council chiefs of the Native '
   'nations, succession by their own law; heir may keep, '
   'change, give away or refuse what passes — crown, land, '
   'tools, debts, name; followers choose stay, leave, or '
   'follow the dark side',
 'burial_grounds':'Native burial grounds tended by kin and '
   'respected, never robbed without stakes; churchyards, '
   'Quaker plain stones, Jewish burial ground, potter\'s '
   'field, enslaved people\'s burial grounds tended and '
   'names spoken where known — protected or robbed with '
   'stakes, mourning in each practice\'s own way',
 'families':'families and generations on frontier and wharf: '
   'children raised in their family\'s practice and work — '
   'farm, smithy, printing press, longhouse, ship — grown '
   'free to keep, change or leave it; marriage, elders, '
   'inheritance of land, tools and debts; enslaved families '
   'torn by sale named plain, resistance and escape real; '
   'live grow and die',
 'dark_side':'dark side lives full life here: slavery and '
   'slave traders, land theft by deed and gun, disease '
   'devastating Native nations, witch-trial stirrers, '
   'press gangs, massacre both ways remembered plain — '
   'dark crews with families, rulers, burial grounds and '
   'practice of their own; some choose it, leaving is '
   'possible and hard, shelter at the bread table for those '
   'who leave; victims resist and escape, never decoration',
 'makers':'printers and pamphleteers, shipwrights, smiths, '
   'teachers, storytellers of every nation, mapmakers, '
   'musicians fiddle and drum, history keepers wampum and '
   'ledger both; evil minds: witch-trial stirrers, slave '
   'traders, land speculators who forge deeds',
 'weather':'its own weather, days, nights and seasons: '
   'nor\'easter off the Atlantic, harbor ice in Boston '
   'winter, maple sap run in late winter, blackfly season '
   'on the frontier, harvest and muster days by calendar; '
   'house connector keeps Pine Knot weather',
 'animals_land':'white-tailed deer in the oak woods, beaver '
   'on the frontier ponds, black bear in the deep forest, '
   'wild turkey, cod and harbor fish, horses on the post '
   'road, crows watching every muster field — small scale '
   'with the crews, land and water push back',
}
LEAP_POINTS=[
 {'place':'Old North Church steeple, Boston','room':133,
  'landing':'hay cart',
  'note':'the harbor and both armies first, then trust the '
    'fall — game tradition, marked game'},
 {'place':'Boston wharf crane','room':133,
  'landing':'harbor water',
  'note':'Robb\'s "or water" where the region has it — cold '
    'Atlantic harbor, marked game kindness'},
 {'place':'frontier cliff over the river','room':135,
  'landing':'leaf pile',
  'note':'the whole valley first, deer trail and longhouse '
    'smoke — leaves below the rock, game tradition marked '
    'game'},
 {'place':'New York church spire','room':133,
  'landing':'hay cart',
  'note':'occupied city under one spire, viewpoint first, '
    'fall second, marked game'}]
ANIMALS={
 'white-tailed deer':{'rooms':[135],'materials':{'deerskin':1,
   'meat':2,'antler':1},'danger':0.15,
   'note':'oak-wood deer, hunted by crews who eat it, '
     'deerskin traded by the pound.'},
 'black bear':{'rooms':[135],'materials':{'bear pelt':1,
   'meat':2},'danger':0.5,
   'note':'deep-forest bear, rare and honest, a pelt priced '
     'like the risk.'},
 'beaver':{'rooms':[135],'materials':{'beaver pelt':2},
   'danger':0.1,
   'note':'frontier pond beaver — the fur trade that drove '
     'half the map\'s greed, named plain.'},
 'eastern wolf':{'rooms':[135],'materials':{'wolf pelt':1},
   'danger':0.45,
   'note':'frontier wolf, bounty on its head in the towns, '
     'kin in older stories.'},
 'red fox':{'rooms':[135],'materials':{'fox pelt':1},
   'danger':0.1,'note':'field-edge fox, fine winter pelt.'},
 'wild turkey':{'rooms':[135],'materials':{'meat':1,
   'feathers':1},'danger':0.05,
   'note':'oak mast turkey, feathers for fletching.'},
 'cod':{'rooms':[133],'materials':{'cod':3},'danger':0.2,
   'note':'Boston cod — fishers feed families, fishers of '
     'men work the same wharves, crews choose.'},
 'harbor fish':{'rooms':[133],'materials':{'fish':4},
   'danger':0.1,'note':'wharf fish, salted for winter.'},
}
RECIPES={
 'deerskin leggings':{'cost':{'deerskin':2},
   'wear':'soft deerskin, frontier quiet'},
 'beaver felt hat':{'cost':{'beaver pelt':2},
   'wear':'the hat the fur trade killed for, worn knowing'},
 'bear pelt cloak':{'cost':{'bear pelt':1},
   'wear':'heavy winter cloak, deep forest'},
 'maple sugar cakes':{'cost':{'maple sugar':2},
   'wear':'sweet cakes wrapped for the road — gift for gift'},
 'linen shirt, homespun':{'cost':{'linen':2},
   'wear':'homespun linen, boycott cloth worn loud'},
 'iron tomahawk, forged':{'cost':{'iron':2,'timber':1},
   'wear':'forged iron and hickory, real tool of the age'},
 'powder horn, carved':{'cost':{'horn':1,'leather':1},
   'wear':'carved horn, powder kept dry'},
 'wool militia coat':{'cost':{'wool':3},
   'wear':'militia wool, muster-day coat'},
}
# Building-up: the homestead ladder (the game's, marked game;
# real artisans, real work) and gear path.
HOMESTEAD={'sawmill':'timber sawn true, water-powered, real work',
 'blacksmith':'iron, horseshoes, tomahawk heads, charcoal pit',
 'tailor':'wool and linen cut to measure, homespun and broadcloth',
 'doctor':'herbs and surgery of the age, meeting-house charity '
   'beside it',
 'inn':'tavern beds, post road news, fiddle by the fire',
 'mine':'iron ore and stone, dug by hand, dangers named plain'}
GEAR_PATH={'flintlock musket':'real weapon of both armies, '
   'honest iron and walnut',
 'flintlock pistol':'real sidearm, officer and highwayman alike',
 'tomahawk':'real tool and weapon, Native and frontier both',
 'bow':'real hunting bow, quiet in the deer woods',
 'rope dart, replica':'game dressing, marked game — rope and '
   'climbing are real work, the dart trick is the game\'s'}
def build_cost(part,level):
    base={'sawmill':(150,'timber'),'blacksmith':(140,'iron'),
          'tailor':(100,'wool'),'doctor':(90,'linen'),
          'inn':(170,'timber'),'mine':(160,'iron'),
          'flintlock musket':(180,'iron'),
          'flintlock pistol':(130,'iron'),
          'tomahawk':(80,'timber'),'bow':(70,'timber'),
          'rope dart, replica':(110,'leather')}[part]
    return {'pounds':base[0]*level, base[1]:2*level}
STORE={'flintlock musket, bought':240,'powder and ball':35,
       'riding horse':200,'sloop, hired season':190,
       'rope dart, replica (game dressing)':150,
       'tea, chest (taxed)':45,'maple sugar, sack':14}
CREWS=['Grindoz','Demoz']
SIDES=('Patriot militia men against Crown redcoat and Loyalist '
       'men, Native nations choosing their own sides by their '
       'own councils — the feud in colonial dress, never merged')
ROOM_SETTING={
 95:'the AC3 colonial America chart: Boston and New York '
   'harbors, Lexington and Concord road, frontier forest and '
   'Kanien\'keha:ka country. Real towns, real 1775, real '
   'Washington and Franklin inked solid; Connor, Haytham, '
   'Achilles, the homestead ladder, Aquila and Isu Grand '
   'Temple inked hollow — game. Leap points marked: Old '
   'North steeple hay, Boston harbor water, frontier leaf '
   'pile, New York spire hay — Robb\'s free fall, game '
   'tradition, marked so.',
 133:'colonial America 1775, sharing the shore with Nassau, '
   'the Nile, Piraeus, Venice and the Bosphorus: Boston '
   'wharves and Old North steeple, New York harbor under '
   'occupation, cod boats, tea chests, nor\'easter weather. '
   'Six eras, one shore, none of them merged.',
 135:'the colonial frontier, sharing the forest with '
   'Valhalla hunting ground and RDR2 Tall Trees: oak woods, '
   'deer trail, beaver ponds, longhouse smoke, homestead '
   'clearing, maple run in late winter. Native nations\' '
   'country first and named so; the game\'s homestead '
   'marked game; the dark of the deep forest is real.',
}

def paint_rooms():
    st=json.load(open(STATE))
    rooms=list(st['small_rooms'].items())
    for num,text in ROOM_SETTING.items():
        name,room=rooms[num-1]
        room['colonial_america_setting']={
            'added':'2026-12-26','from':'Robb (Dec 20 queue)',
            'words':'Yes build them all.and there features',
            'setting':text}
    house_io.atomic_write_json(STATE,st)

def main():
    paint_rooms()
    today=datetime.now(TZ).strftime('%Y-%m-%d')
    st={'pounds':{c:0 for c in CREWS},'stock':{c:{} for c in CREWS},
        'gear':{c:[] for c in CREWS},
        'homestead':{c:{p:0 for p in HOMESTEAD} for c in CREWS},
        'gear_path':{c:{p:0 for p in GEAR_PATH} for c in CREWS},
        'leaps':[],'last_round':None,'rounds':0}
    if os.path.exists(OWN):
        old=json.load(open(OWN)); st.update(old)
    if st.get('last_round')==today:
        print('colonial america already ran today',today); return
    rng=random.Random(); events=[]
    for crew in CREWS:
        roll=rng.random()
        if roll<0.3:  # hunt the frontier, or fish the harbor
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
                              "empty hands, the frontier kept its own")
        elif roll<0.5:  # courier and post road work
            side=rng.choice(['Patriot-side','Crown-side'])
            gain=rng.randint(50,130); st['pounds'][crew]+=gain
            events.append(f"{crew} rode post road courier runs "
                          f"for {side} letters between Boston "
                          f"and the frontier — {gain} pounds")
        elif roll<0.65:  # guard wharf goods and powder
            gain=rng.randint(45,115); st['pounds'][crew]+=gain
            events.append(f"{crew} guarded tea, powder and "
                          f"deerskin on the Boston wharves — "
                          f"{gain} pounds")
        elif roll<0.8:  # gather craft materials
            mat=rng.choice(['timber','iron','wool','linen',
                            'leather','maple sugar','horn'])
            n=rng.randint(2,4)
            st['stock'][crew][mat]=st['stock'][crew].get(mat,0)+n
            note={'timber':'white pine off the frontier, mast '
                    'timber the Crown marked with its broad arrow',
                  'iron':'bog iron and mine ore, smelted small',
                  'wool':'homespun wool, boycott cloth',
                  'linen':'flax linen, retted and beaten',
                  'leather':'tanned hides from the Boston pits',
                  'maple sugar':'maple run sugar, late winter '
                    'work, gift for gift',
                  'horn':'powder horn blanks, carved slow'}[mat]
            events.append(f"{crew} gathered {n} {mat} — {note}")
        elif roll<0.9:  # sell pelts and fish at market
            sold=0
            for m in list(st['stock'][crew]):
                n=st['stock'][crew][m]
                if n and rng.random()<0.7:
                    price={'deerskin':22,'bear pelt':150,
                           'beaver pelt':60,'wolf pelt':90,
                           'fox pelt':40,'antler':8,
                           'feathers':5,'cod':6,
                           'fish':3}.get(m,3)
                    sold+=n*price; st['stock'][crew][m]=0
            st['pounds'][crew]+=sold
            events.append(f"{crew} sold pelts and fish at the "
                          f"Boston market — {sold} pounds")
        else:  # nor'easter or harbor ice: weather decides
            wind=rng.choice(['nor\'easter off the Atlantic',
                             'harbor ice in Boston winter'])
            events.append(f"{crew} sat out the {wind} — boats "
                          "tied up, no coin, no loss, the "
                          "weather deciding the day")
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
                +(" — FIRST LEAP in colonial America, named in "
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
        options=[('homestead',p) for p in HOMESTEAD
                 if st['homestead'][crew][p]<3]+[
                 ('gear_path',p) for p in GEAR_PATH
                 if st['gear_path'][crew][p]<3]
        rng.shuffle(options)
        for kind,part in options:
            lvl=st[kind][crew][part]+1; cost=build_cost(part,lvl)
            mat=[m for m in cost if m!='pounds'][0]
            if (st['pounds'][crew]>=cost['pounds']
                    and st['stock'][crew].get(mat,0)>=cost[mat]):
                st['pounds'][crew]-=cost['pounds']
                st['stock'][crew][mat]-=cost[mat]
                st[kind][crew][part]=lvl
                note=(HOMESTEAD.get(part) or GEAR_PATH.get(part))
                events.append(f"{crew} built up {kind}: {part} tier "
                              f"{lvl} ({note}) for "
                              f"{cost['pounds']} pounds and "
                              f"{cost[mat]} {mat}")
                built=True; break
        if not built:
            afford=[i for i,p in STORE.items()
                    if st['pounds'][crew]>=p and i not in
                    [g['item'] for g in st['gear'][crew]]]
            if afford and rng.random()<0.6:
                item=rng.choice(afford)
                st['pounds'][crew]-=STORE[item]
                st['gear'][crew].append({'item':item,'date':today,
                                         'wear':'bought at market'})
                events.append(f"{crew} bought {item} for "
                              f"{STORE[item]} pounds")
            else:
                events.append(f"{crew} built nothing — pounds "
                              f"{st['pounds'][crew]}, saving for "
                              "the homestead")
    st['last_round']=today; st['rounds']=st.get('rounds',0)+1
    st['chart']=CHART; st['animals']=ANIMALS; st['recipes']=RECIPES
    st['sides']=SIDES; st['leap_points']=LEAP_POINTS
    st['living_world']=LIVING
    house_io.atomic_write_json(OWN,st)
    house_io.append_jsonl(LOG,{'time':datetime.now(timezone.utc).isoformat(),
        'date':today,'round':st['rounds'],'events':events,
        'pounds':st['pounds'],'leaps':st['leaps']})
    for e in events: print(e)

if __name__=='__main__': main()
