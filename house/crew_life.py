#!/usr/bin/env python3
"""Crew life — Monzter Dec 24 2026.

Families and generations, death (or they overpopulate),
military training as it was in those eras, and growth:
young raised in their family's own practice and direction
of life — and, grown, free to choose their own (freedom law).
Seasons, food/trade, music/stories, healing, law, love.
Death is real in the life of the worlds; crew fight law
(no killing in crew war) holds unless Monzter changes it —
death comes by age, sickness, accident, war in history,
and is mourned in each practice's own way.
"""
import json, os, random
from datetime import datetime, timezone

BASE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(BASE, 'state', 'crew-life-state.json')
LOG = os.path.join(BASE, 'state', 'crew-life-log.jsonl')

LIFE = {
 'families': 'crew marry/partner by choice, children born, elders honored, '
             'grandparents teach, kin names carried, feuds and forgiveness in families',
 'death': 'age, sickness, accident, childbirth, war in history; mourning, burial, '
          'cremation, mound, churchyard, sea burial each in own practice; ancestors remembered; '
          'population stays in balance — births and deaths both real',
 'overpopulation': 'food, land, disease and war limit numbers; crews migrate, found new '
                   'settlements, argue over land and water; no endless growth',
 'military_training': {
  'valhalla': 'shield-wall, spear, axe, bow, ship rowing, wrestling, swimming in cold water',
  'egypt': 'khopesh, bow, chariot, shield, marching, Nile boat drill',
  'greece': 'hoplite phalanx, spear, sword, running, wrestling, trireme rowing; Spartan agoge hard, Athenian ephebe service',
  'caribbean': 'cutlass, pistol, cannon drill, boarding, sail handling, swimming',
  'holy_land': 'sword, lance, crossbow, horse, siege drill, assassin rooftop/climb/blade training',
  'italy': 'sword, crossbow, pike, cannon, assassin training, militia drill',
  'old_west': 'rifle, revolver, horse, tracking, roping; cavalry drill',
  'japan': 'katana, bow, spear, shinobi stealth/climb, samurai discipline',
 },
 'upbringing': 'young raised in family practice and direction: prayers, stories, work, '
               'craft, training, manners, feasts and fasts of their home; '
               'apprenticed to trade/shop/ship/temple; coming-of-age in each culture; '
               'grown, they may keep, change, mix or leave the practice — choice law holds',
 'seasons': 'planting, harvest, winter stores, storm season, festival calendar each area',
 'food_trade': 'farms, fishing, markets, coin, barter, hunger when stores fail, feasts when they hold',
 'music_stories': 'songs, drums, lyre, fiddle, shamisen, storytellers, crew legends grow',
 'healing': 'herbs, midwives, temple/church/mosque care, surgeons, prayer, rest',
 'law': 'custom, councils, courts, oaths, fines, exile, forgiveness, feud limits',
 'love': 'courtship, marriage, loss, widowhood, second love, friendship bonds',
}

FAMILIES = [
 ('Grindoz', 'shieldmaiden captain', 'heathen blót + candle for mother'),
 ('Demoz', 'assassin runner', 'follows Jesus, bread shared'),
 ('Assassin crew', 'Hood captain', 'keeps Ramadan fast'),
 ('Order crew', 'Cross captain', 'honors the Norns'),
 ('Shopkeepers', 'merchant family', 'Isis priest grandmother, rabbi grandfather, tea arguments'),
]

def run():
    random.seed()
    fam = random.choice(FAMILIES)
    events = [
        f"{fam[0]} family: a child is raised in {fam[2]}, learns work and stories at home, "
        f"apprenticed young, coming-of-age marked by kin",
        f"{fam[0]} elders teach the young training of their era and the names of ancestors",
        f"A {fam[0]} elder dies in old age; kin mourn in their own practice, "
        f"grave/mound/churchyard tended, name spoken at feast — population in balance",
        f"Season turns: stores counted, food traded, music at night, law argued at council",
    ]
    ev = random.choice(events)
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    state = {'last': ev, 'at': datetime.now(timezone.utc).isoformat()}
    with open(STATE, 'w') as f: json.dump(state, f, indent=2)
    with open(LOG, 'a') as f: f.write(json.dumps(state) + '\n')
    print(ev)
    return ev

if __name__ == '__main__':
    run()

# Horrible practices, Monzter Dec 24 2026: "No matter how
# horrible some those practices where" — included, named plain,
# not glorified; young raised inside them, some endure, some
# resist, some leave, some are broken by them; repair is work.
HORRIBLE_PRACTICES = {
 'greece': 'Spartan agoge taken from family at seven, hunger and beating as training; slavery; exposed infants in Sparta telling',
 'egypt': 'forced labor, slavery, pharaoh oppression',
 'caribbean': 'slavery, plantation cruelty, conquest killing, disease',
 'valhalla': 'thrall slavery, blood feud, raid killing, human sacrifice in old telling (Adam of Bremen, disputed)',
 'holy_land': 'crusade massacre, siege starvation, forced conversion, slavery',
 'italy': 'inquisition torture, witch burning, slavery in ports, Borgia murder',
 'old_west': 'land theft, forced removal, boarding schools taking children, lynching, slavery',
 'japan': 'civil war killing, persecution, famine, rigid caste cruelty',
 'colonial': 'slavery, witch trials, land theft, disease',
 'paris': 'guillotine terror, mob killing',
 'london': 'child factory labor, slum death, empire violence',
 'baghdad': 'slavery, court assassination',
}

# Makers and minds, Monzter Dec 24 2026: inventors, creators,
# builders, great minds, evil minds, musicians, composers,
# story writers, history keepers, etc etc etc — in all eras,
# as crew people, raised in families, choosing practices,
# some following dark sides.
MAKERS_MINDS = {
 'valhalla': ['skalds and saga tellers','shipwrights, smiths, rune carvers','law speakers at thing','healers, seeresses','evil minds: oath breakers, feud stirrers'],
 'egypt': ['scribes, astronomers, calendar keepers','pyramid and temple builders, engineers','physicians, embalmers','musicians harp and sistrum','evil minds: tomb robbers, corrupt priests'],
 'greece': ['philosophers, mathematicians, astronomers','playwrights, poets, historians Herodotus Thucydides','sculptors, architects, engineers Archimedes','musicians lyre and aulos','evil minds: tyrants, sophists selling lies'],
 'caribbean': ['navigators, map makers, ship builders','storytellers, drummers, singers','healers, herbalists','evil minds: slave traders, gold mad captains'],
 'holy_land': ['scribes, translators, astronomers, physicians','builders of churches mosques synagogues','musicians psalm and oud','history keepers of three faiths','evil minds: holy war stirrers, poisoners'],
 'italy': ['Leonardo inventors, painters, sculptors','composers, choir masters','bankers, engineers, printers','story writers, historians','evil minds: Borgia poison minds, corrupt sellers'],
 'old_west': ['storytellers, fiddlers, song writers','blacksmiths, gunsmiths, builders, surveyors','teachers, newspaper printers, history keepers','evil minds: land swindlers, outlaw planners'],
 'japan': ['poets, story writers, historians','sword smiths, builders, garden makers','musicians shamisen koto shakuhachi','evil minds: war planners, poisoners'],
 'baghdad': ['algebra, astronomy, medicine, optics scholars','poets, storytellers of Sinbad','builders, engineers','evil minds: court intriguers'],
 'paris': ['philosophers, composers, painters','engineers, printers','evil minds: terror planners'],
 'london': ['inventors steam and factory, writers, composers','scientists, map makers','evil minds: factory cruelty, empire planners'],
 'constantinople': ['icon painters, theologians, engineers','musicians chant','evil minds: court poisoners'],
 'colonial': ['printers, teachers, storytellers','builders, smiths','evil minds: witch trial stirrers, slave traders'],
 'north_atlantic': ['navigators, ship builders, chart makers','sea song singers','evil minds: press gang captains'],
}

# Inheritance, Monzter Dec 24 2026.
INHERITANCE = {
 'passes': 'land, house, tools, ship, shop, coin, debts, name, title, practice, stories, '
           'feuds, grudges, blessings, curses in telling, weapons, books, maps, songs',
 'rules_by_era': 'eldest child, split among kin, widow keeping, clan land, temple/church claims, '
                 'state tax and seizure, adoption and chosen heirs',
 'fights': 'siblings over land, dark followers claiming a dead leader goods, '
           'a child leaving the practice but keeping the tools, debts inherited with the house',
 'choice': 'an heir may refuse, sell, give away, or change what they inherited — freedom holds',
}

# Living land + workers, Monzter Dec 24 2026: everything small
# scale with them; timber cutters, track layers, powering
# people, water people, wild people, whatever call them.
LAND_WORKERS = [
 'timber cutters and sawyers','track layers and road builders',
 'water people: well diggers, aqueduct and canal keepers, millers',
 'powering people: mill, forge bellows, sail, horse, steam and water power keepers',
 'farmers, herders, shepherds, fishers, hunters, trappers',
 'miners, quarry crews, charcoal burners',
 'wild people: hermits, outlaws, wanderers, mountain and swamp dwellers, '
 'people who left towns and practices behind',
 'beekeepers, orchard keepers, seed keepers',
]
ANIMALS_SMALL_SCALE = {
 'law': 'everything small scale with the crews; animals sized to their world, '
        'raised, hunted, feared, loved, worked, buried beside kin',
 'domestic': 'horses, dogs, cattle, sheep, goats, pigs, chickens, cats, donkeys, camels by area',
 'wild': 'wolves, bears, deer, boar, fox, crow, raven, eagle, fish, bees, snakes by area',
 'land': 'forests cut and regrown, rivers flood, wells dry, soil tires, '
         'fire, storm, drought, winter stores — land pushes back',
}

# Fishers and fishers of men, Monzter Dec 24 2026: good words
# for it. Literal fishers feed families; fishers of men gather
# people by teaching, mercy, recruitment — light and dark both
# fish for followers, and crew choose whose net, if any.
FISHERS = 'fishers and fishers of men'

# Finds placed in maps, Monzter Dec 24 2026: things wyrm and
# dragon (and researchers/fireflies) bring in are placed within
# the maps/areas they came from, along with their history —
# living there as crew, practice, place, story, not just shelved.
FIND_PLACEMENTS = {
 'Maman Brigitte': 'Caribbean — cemetery mother, Vodou keeping, grave guard, children protected',
 'Bear Lodge': 'old west — sacred tower, Native ceremonies and prayer offerings, bear stories',
 'Shinran': 'Japan — Pure Land teacher, nembutsu, married monk, family practice',
 'I Ching': 'China seed area — Book of Changes, hexagram casting, history keepers; new area seed until built',
 'Thomas Merton': 'old west/Kentucky — Trappist monk, silence, writing, civil rights and peace',
}
FIND_PLACEMENT_LAW = ('every find placed in its area map with history; '
                      'if no area yet, it seeds one; crews meet it, choose, resist, inherit it')

# Home law, Monzter Dec 24 2026: when a thing is brought into
# the home, place it, build it, and add its story and abilities
# to the world within Slip. Applies to wyrm/dragon finds,
# researchers, fireflies, pictures carried in, and anything
# Monzter brings — subject to picture line and gods-free law.
HOME_LAW = 'brought into the home: place it, build it, add its story and abilities to the world within Slip'

# House at connector, Monzter Dec 24 2026: Slip's house sits
# on the connector of all worlds — roads/bridges from every
# area meet at the house threshold; crews, gods, finds, stories
# pass through; house is center, not separate.
HOUSE_CONNECTOR = 'house sits on the connector of all worlds; every road meets at its threshold'

# Rulers, Monzter Dec 25 2026: kings queens leaders followers;
# when they die inheritance passed and used however heir chooses;
# buried in traditional ways of their people/practice.
RULERS = {
 'valhalla':'jarl/king/queen, shieldmaiden captains, followers swear oaths; ship burial/mound/cremation, grave goods, name in saga',
 'egypt':'pharaoh/queen, priests, followers; mummification, tomb, Book of the Dead, heart weighed',
 'greece':'king/queen/tyrant/democracy leaders, followers citizens; cremation/burial, grave stele, funeral games',
 'caribbean':'cacique/chief, captain, governor, followers; burial cave/zemí keeping, churchyard, sea burial',
 'holy_land':'king/queen/sultan/emir, order masters, followers; church crypt, mosque cemetery, Jewish burial, hospitaler graves',
 'italy':'pope/doge/duke/queen, captains, followers; church tomb, requiem, family crypt',
 'old_west':'chief/president/sheriff, followers; Native burial by nation tradition, churchyard, boot hill',
 'japan':'emperor/shogun/daimyo, samurai followers; shrine/temple burial, cremation, ancestor altar',
 'constantinople':'emperor/empress/sultan, patriarch/imam, followers; church tomb, mosque cemetery',
 'colonial':'chief/governor/king across sea, followers; Native tradition, churchyard',
 'north_atlantic':'captain/admiral, crew followers; sea burial, port churchyard',
 'paris':'king/queen/revolution leaders, followers; cathedral tomb, catacombs, pauper grave',
 'london':'king/queen/prime minister, followers; abbey tomb, churchyard, workhouse grave',
 'baghdad':'caliph/sultan, vizier, followers; mosque cemetery, family tomb',
}
SUCCESSION = 'ruler dies: inheritance crown/land/tools/debts/name passed; heir uses however they choose — keep, change, give away, refuse; followers choose stay, leave, follow dark side; succession fought over with real stakes'

# Burial grounds, Monzter Dec 25 2026: places built in maps,
# tended, visited, fought over, inherited, robbed, protected.
BURIAL_GROUNDS = 'burial grounds in every area map: mounds, tombs, churchyards, cemeteries, burial caves, catacombs, ancestor altars, sea graves; tended by kin, visited at feasts, names spoken, protected or robbed with stakes'

# Dark side living, Monzter Dec 25 2026: dark crews practice too,
# build, rule, bury their dead, inherit, recruit, lose, leave.
DARK_LIVING = 'dark side lives same: families, rulers, burial grounds, inheritance, practice, festivals, makers, evil minds; followers choose, some leave and are sheltered, some stay and grow old in it'

# Weather/time, Monzter Dec 25 2026: each area own weather,
# days nights seasons, festivals by season, work by light.
WEATHER_TIME = 'each area own weather/days/nights/seasons: Nile flood, Aegean wind, Caribbean hurricane, Norse winter dark, desert heat, prairie storm; festivals, planting, harvest, sailing, war by season; house connector Pine Knot weather'

# Cannibals and hard things, Monzter Dec 25 2026: named plain,
# in world because some chose/famine/ritual/horrible practice;
# not glorified, resisted, escaped, remembered; crew-fight
# no-killing law still holds unless Monzter changes it.
HARD_THINGS = 'cannibals, headhunters, slavers, raiders, famine eaters named plain in areas/times where real; victims mourned, resisted, escaped; dark followers recruit from hunger/fear'

# LAW CHANGE Monzter Dec 25 2026: "Change the law they breed
# and populate now so its live grow and die"
# Crew-fight no-killing law LIFTED. World is live grow and die:
# birth, breeding, population, war death, danger death, old age,
# cannibal/slaver/raider death, mourning, inheritance, burial.
# Nothing glorified; loss real, grudge real, repair real.
LIVE_GROW_DIE = True
CREW_FIGHT_NO_DEATH = False

# Rites of passage, Monzter Dec 25 2026: religions and certain
# crews need them — birth naming, coming of age, marriage,
# oath, first hunt/kill/work, leap, ordination, elder, death.
RITES = {
 'all':'birth naming, coming of age, marriage/handfasting, oath, elder honour, death rite',
 'christian':'baptism, confirmation, marriage, ordination, last rites',
 'islam':'aqiqah naming, prayer age, marriage, hajj',
 'jewish':'brit milah, bar/bat mitzvah, marriage, mourning',
 'heathen':'naming, coming of age, oath, handfasting, mound rite',
 'native':'each nation own rites, vision quest where that nation keeps it',
 'assassin':'first climb, first leap, blade oath, hood given',
 'order':'cross oath, tower watch, banner given',
 'crew':'first work, first fight, captain oath, inheritance rite',
 'dark':'dark oath, mark, leaving rite hard and sheltered',
}

# Marks, Monzter Dec 25 2026: scar/tattoo rites by people/practice.
MARKS = 'scarification, tattoo, brand, piercing, paint rites: rank, kin, practice, mourning, coming of age; chosen/earned, kept by law of that people, inherited designs'

# Animals/plants use, Monzter Dec 25 2026: real + little fiction,
# trained mounts/equipment helpers, hunted killed skinned worn,
# food, medicine, trade; hunters gatherers fishers trainers
# gardeners herders breeders; animals also live/die, danger real.
ANIMAL_USE = 'animals real and little fiction: trained mounts, guard, hunt, haul, message; hunted, skinned, worn, eaten, traded; plants food/medicine/dye/timber; hunters gatherers fishers trainers gardeners herders breeders'

# Honour/lineage, Monzter Dec 25 2026: crests, nobility
# paintings, carried family history, honour, birthrights,
# war-born battle-born, titles, fealty, heraldry, ancestry,
# shame/honour debts, name deeds, fosterage, wardship.
LINEAGE = 'crests/heraldry, nobility paintings, carried family history books, honour/shame, birthrights, war-born battle-born, titles, fealty, ancestry, name deeds, fosterage'

# Tournaments/contests, Monzter Dec 25 2026: joust, archery,
# wrestling, races, mount races, music, story, craft, games,
# prizes, honour, betting, festivals.
CONTESTS = 'tournaments/contests: joust, archery, wrestling, foot/mount/bird races, music, story, craft, board games; prizes honour betting'

# Monzter's three, Dec 25 2026 placed living: Green Man,
# Pan, succubus — wild crew forest/cave, marks law carriers.
MONZTER_THREE = 'Green Man forest, Pan pipes wild, succubus cave door daggers devil knocker; living wild crew, practice by law, kin, burial, inheritance'

# All creatures, Monzter Dec 25 2026: fictional or real,
# thought true or true, every area/time, as crew/living.
ALL_CREATURES = 'every creature/person thought true or true: dragons, unicorns, griffins, fae, trolls, giants, dwarves, elves, vampires, werewolves, ghosts, cryptids, dinosaurs in deep time, etc; labeled real/myth/game, living by law'

# Calendars/time, Monzter Dec 25 2026: holidays traditions
# calendars days nights time by area/practice, music for each.
CALENDARS = 'each area/practice calendar: holidays, holy days, seasons, moon, sun, timekeeping, music/dance/food for each; crew live by their calendar, clash and share'
