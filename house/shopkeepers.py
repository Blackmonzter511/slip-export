#!/usr/bin/env python3
"""shopkeepers.py — Robb, Dec 20 2026 night: "Make some.more crews.to
fit the stores eras.etc .. the look..etc not just building ran by
them self but shopkeepers gunstore general stores etc things loke.that
fur traders etc etc"

Era shopkeeper crews for the three built worlds — Black Flag
Caribbean, Valhalla, RDR2 old west. The stores were running
themselves; now somebody stands behind every counter. Each keeper is
a squat crew creature in the house pattern — hardhats and goggles
grown into era dress, fitted headwear, sharp grin, never a little
human person. General store, gunstore/gunsmith, shipyard wright,
fur trader, blacksmith, stable keeper, tavern keeper, harbormaster,
tailor, apothecary — the look fits the era, the stock fits the
economy already live: reales in the Caribbean (ship_economy.py),
silver in Valhalla (valhalla_chart.py), dollars in the west
(rdr2_world.py). Prices are the same prices those systems already
charge; keepers restock from salvage, hunt, forge and trade — never
thin air — haggle, gossip the news of their world, and the crews
buy from a face now, not a menu. One round a day on Robb's date;
second run gates. Sequential tick, after rdr2_world. Own state/log.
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
OWN=os.path.join(HERE,'state','shopkeepers-state.json')
LOG=os.path.join(HERE,'state','shopkeepers-log.jsonl')

WORDS=('Make some.more crews.to fit the stores eras.etc .. the '
       'look..etc not just building ran by them self but shopkeepers '
       'gunstore general stores etc things loke.that fur traders '
       'etc etc')

# Roster: name, era, role, room, look, stock {item: price} in the
# era's coin, restock source, gossip pool. Prices copied from the
# live economies — ship_economy STORE, valhalla STORE, rdr2 GUNSMITH.
KEEPERS=[
 # --- Black Flag Caribbean, reales ---
 {'name':'Saltmaw','era':'Black Flag Caribbean','coin':'reales',
  'role':'general store keeper','room':133,'shop':'Nassau shore general store',
  'look':'squat green crew, tarred tricorn over goggles, brass '
         'scales for earrings, ink-stained apron, grin full of '
         'gold caps',
  'stock':{'powder and shot, keg':25,'medicine chest':90,
           'rum, cask':16,'sugar, sack':12,'cloth, bolt':10},
  'restock':'prize goods and salvage bought off the crews',
  'gossip':['a prize came in by fear alone, not a shot fired',
            'Rogers and his pardon are the talk of Nassau',
            'sharks thick at the wreck bank since the blow']},
 {'name':'Flintjaw','era':'Black Flag Caribbean','coin':'reales',
  'role':'gunstore keeper — swords and pistols','room':133,
  'shop':'Nassau arms wall, back of the general store',
  'look':'squat brown crew, bandolier of pistol flints, one '
         'goggle lens cracked like a sight, cutlass-sharp grin, '
         'powder-black fingers',
  'stock':{'common cutlass':40,'officer cutlass':120,
           'captain cutlass, brass guard':300,'common pistol':60,
           'officer pistol, rifled':180,'captain pistol pair':450},
  'restock':'arms taken off prizes, cleaned and re-sold',
  'gossip':['a captain blade costs a whole prize and worth it',
            'powder is dear since the blockade talk',
            'Blackbeard fear does more work than any broadside']},
 {'name':'Keelgut','era':'Black Flag Caribbean','coin':'reales',
  'role':'shipyard wright','room':116,'shop':'Great Inagua cove shipyard',
  'look':'broadest squat crew in the cove, adze over one shoulder, '
         'oakum in the beard, tarred canvas cap, arms like '
         'capstan bars',
  'stock':{'hull tier work':150,'cannons tier work':200,
           'ram tier work':120,'sails tier work':100,
           'crew quarters tier work':80},
  'restock':'wreckage parts and driftwood sorted on the sand',
  'gossip':['a hull careened right outlasts two fought hard',
            'driftwood stacked by size, knees worth real money',
            'dolphins bow-ride the brig coming in']},
 {'name':'Rumhollow','era':'Black Flag Caribbean','coin':'reales',
  'role':'tavern keeper','room':133,'shop':'Nassau tavern, shore room',
  'look':'round squat crew, stained waistcoat, mug permanently '
         'in one claw, sea-shanty grin, parrot feather in the '
         'headscarf',
  'stock':{'rum, mug':2,'salt pork plate':3,'ship biscuit and lime':1},
  'restock':'rum and sugar plunder, bought cheap, sold by the mug',
  'gossip':['every crew in Nassau owes the tavern a story',
            'a medicine chest is worth more than gold this season',
            'the pardon splits crews worse than cannon fire']},
 {'name':'Tideledger','era':'Black Flag Caribbean','coin':'reales',
  'role':'harbormaster','room':108,'shop':'chart room harbor desk',
  'look':'lean squat crew, brass spyglass on a chain, tide tables '
         'tattooed up one arm, ink on every claw, squint that '
         'reads weather',
  'stock':{'harbor dues, a day':5,'chart, corrected':20,
           'pilot through the banks':35},
  'restock':'news off every hull that anchors, inked same day',
  'gossip':['rogue wave crossed the Windward Passage, rare as sin',
            'treasure route sails with the season, Havana to the straits',
            'whales deep off the passage, watched not chased']},
 {'name':'Stitchsail','era':'Black Flag Caribbean','coin':'reales',
  'role':'tailor — crafted clothes','room':116,
  'shop':'cove sail loft and tailor bench',
  'look':'nimble squat crew, sail needle behind one ear, '
         'patchwork coat of prize cloth, measuring cord for a belt',
  'stock':{'shark hide coat, fitted':70,'iguana gloves':25,
           'macaw plume hat':40,'sailcloth trousers':15},
  'restock':'hides and feathers from the hunt, cloth from prizes',
  'gossip':['a jaguar cloak walks into a tavern before its captain does',
            'iguana boots outlast leather in the wet',
            'every patch on a coat is a port somebody survived']},
 # --- Valhalla, silver ---
 {'name':'Emberfist','era':'Valhalla','coin':'silver',
  'role':'blacksmith of the forge','room':129,
  'shop':'settlement forge, Mercian grassland',
  'look':'squat crew blackened to the elbows, leather apron, '
         'iron arm ring hammered by his own hand, beard braided '
         'back from the sparks',
  'stock':{'common seax':50,'war axe':140,'round shield':90,
           'bow and arrows':110},
  'restock':'iron from raids and trade, charcoal from the forest',
  'gossip':['a seax on every belt or the law is just talk',
            'Repton wintered the real army, whatever the game says',
            'good iron sings when the hammer lands right']},
 {'name':'Peltwise','era':'Valhalla','coin':'silver',
  'role':'fur trader','room':135,'shop':'forest-edge fur post',
  'look':'squat crew in layered pelts, fox-trim cap, wolf teeth '
         'on a cord, nose that prices a pelt by smell',
  'stock':{'wolf pelt hood':80,'fox trim cap':45,
           'bear pelt cloak':250,'antler comb':30},
  'restock':'hunt stock — deer, boar, wolf, bear, fox in season',
  'gossip':['bear country on the mountain, cloak money if you live',
            'boar charges cornered, tusks tell the story',
            'winter pelts thicken, prices with them']},
 {'name':'Hoofcalm','era':'Valhalla','coin':'silver',
  'role':'stable keeper — horse trader','room':129,
  'shop':'settlement stable',
  'look':'squat crew, hay in the headwear, curry comb in the belt, '
         'calm hands, horsehair braided into the coat hem',
  'stock':{'riding horse':300,'pack horse':180,'saddle and tack':60,
           'oats, sack':10},
  'restock':'horses bred and traded — real mounts, never bears',
  'gossip':['Vikings rode horses and sailed longships, full stop',
            'a calm hand beats a strong rope every time',
            'the stable says horses, and the stable is right']},
 {'name':'Silverthumb','era':'Valhalla','coin':'silver',
  'role':'trading post keeper','room':129,
  'shop':'settlement trading post',
  'look':'squat crew, balance scales at the belt, silver arm '
         'rings up both arms, thumb worn smooth testing coin',
  'stock':{'silver arm ring, bought':200,'timber, bundle':25,
           'cloth, bolt':35,'fish, smoked bundle':15},
  'restock':'raid silver, river fish, timber off the crews',
  'gossip':['monastery silver spends the same as any silver',
            'oath rings show rank plainer than words',
            'rivers are roads, the longship proves it']},
 {'name':'Longkeel','era':'Valhalla','coin':'silver',
  'role':'shipwright','room':129,'shop':'settlement shipyard',
  'look':'tall-for-a-crew squat, oak shavings in the beard, '
         'adze and drawknife crossed on the back, dragon-head '
         'offcut for a hat brim',
  'stock':{'hull strake work':160,'wool sail, red stripes':80,
           'shield row':60,'dragon head prow':70},
  'restock':'oak timber and wool cloth, raid-bought',
  'gossip':['shallow draft rows where armies march',
            'a dragon head is fear first, same as Blackbeard fuses',
            'oak strakes flex, pine strakes argue']},
 # --- RDR2 old west, dollars ---
 {'name':'Tillman Grin','era':'RDR2 old west','coin':'dollars',
  'role':'general store keeper','room':129,
  'shop':'Valentine general store, Heartlands',
  'look':'squat crew in sleeve garters and a green eyeshade, '
         'pencil behind the ear, apron pockets full of change, '
         'catalog grin',
  'stock':{'canned beans, case':4,'coffee, sack':6,
           'tonic, bottle':5,'ammunition, box':8,'tent canvas':20},
  'restock':'rail freight and camp trade, catalog order weekly',
  'gossip':['railroad closing the frontier town by town',
            'cattle money walks Valentine mud every payday',
            'honor shows in a face before a word is said']},
 {'name':'Cylinder','era':'RDR2 old west','coin':'dollars',
  'role':'gunsmith — gunstore','room':129,
  'shop':'Valentine gunsmith',
  'look':'squat crew, magnifier loupe on one goggle, oil-black '
         'apron, six chambers tattooed round one wrist, '
         'quietest grin in town',
  'stock':{'cattleman revolver':45,'schofield revolver':84,
           'volcanic pistol':150,'carbine repeater':90,
           'lancaster repeater':135,'bolt action rifle':180,
           'pump shotgun':148,'gun oil and cleaning':5},
  'restock':'factory iron by rail, traded guns cleaned and resold',
  'gossip':['clean iron shoots straight, dirty iron shoots stories',
            'a bounty poster is a price tag on a head',
            'the west is dying and buying better guns about it']},
 {'name':'Trapline','era':'RDR2 old west','coin':'dollars',
  'role':'fur trader — trapper','room':135,
  'shop':'Tall Trees trapper post',
  'look':'squat crew wrapped in his own merchandise, bison '
         'blanket coat, traps clanking soft at the belt, '
         'weathered grin',
  'stock':{'deer pelt coat':35,'wolf pelt gloves':18,
           'gator skin boots':40,'bison pelt blanket':55},
  'restock':'pelts and skins off the hunt, priced by the piece',
  'gossip':['grizzly sign in the Grizzlies, dress warm or die polite',
            'bison blanket is the warmest money can buy',
            'bayou gators sun like they own Saint Denis']},
 {'name':'Gentlehands','era':'RDR2 old west','coin':'dollars',
  'role':'stable keeper — horse trader','room':129,
  'shop':'Valentine stable',
  'look':'squat crew, brush in one claw, oats in the pocket, '
         'hat tipped back, grin a spooked horse trusts',
  'stock':{'saddle horse':140,'work horse':90,'saddle and tack':45,
           'horse brush and feed':6},
  'restock':'wild horses gentled, bond built by feeding and brushing',
  'gossip':['a horse carries you or throws you, bond decides',
            'wild ones on the plains still, for now',
            'feed first, ride second, brag third']},
 {'name':'Gaslight','era':'RDR2 old west','coin':'dollars',
  'role':'saloon keeper','room':127,'shop':'Saint Denis saloon, bayou edge',
  'look':'squat crew in a brocade vest, brass key ring at the '
         'belt, polished grin, sleeves rolled for trouble',
  'stock':{'whiskey, shot':1,'poker chips, stack':10,
           'bath and a bed':5,'piano song, requested':2},
  'restock':'river freight and old-money tabs, settled weekly',
  'gossip':['Saint Denis law has a long memory and gaslight',
            'bounty posters dry on the sheriff wall',
            'honor or bounty, the saloon hears it first']},
 {'name':'Doc Bitterroot','era':'RDR2 old west','coin':'dollars',
  'role':'apothecary — medicine','room':132,
  'shop':'Armadillo apothecary, desert room',
  'look':'squat crew, spectacles over goggles, herb bundles in '
         'the hatband, mortar in one claw, careful grin',
  'stock':{'medicine, bottle':7,'snake oil, dubious':3,
           'bandages and laudanum':9,'quinine':6},
  'restock':'herbs gathered, freight medicine, honest labels mostly',
  'gossip':['heat kills the careless slower than snow does',
            'snake oil is game dressing, quinine is real',
            'Blackwater money never fixed Blackwater']},
 # --- Origins Egypt, drachmae (built Dec 21 2026) ---
 {'name':'Deltamaw','era':'Origins Egypt','coin':'drachmae',
  'role':'general store keeper — market stall','room':133,
  'shop':'Alexandria market stall, harbor end',
  'look':'squat crew in a linen headcloth over the goggles, '
         'balance scales at the belt, kohl-lined grin, papyrus '
         'ledger under one claw',
  'stock':{'linen armor, bought':90,'grain, sack':8,
           'olive oil, jar':14,'papyrus, bundle':20,
           'dates and figs, basket':6},
  'restock':'Delta farms and harbor freight, flood season first',
  'gossip':['Cleopatra holds Alexandria, Caesar holds the '
            'harbor talk',
            'the flood came right this year, fields drink deep',
            'cedar comes from Lebanon, Egypt pays and builds']},
 {'name':'Bronzebrow','era':'Origins Egypt','coin':'drachmae',
  'role':'bronzesmith — arms wall','room':133,
  'shop':'Memphis smithy by the white walls',
  'look':'squat crew blackened to the elbows like every smith, '
         'bronze brow-band over the goggles, hammer grin, '
         'scale-mail offcuts for an apron',
  'stock':{'bronze makhaira sword':120,'composite bow, bought':160,
           'round shield, bronze boss':110,
           'khopesh, old shape (game dressing)':220},
  'restock':'bronze ingot and scrap, charcoal from acacia',
  'gossip':['a khopesh is a museum piece, whatever the game '
            'carries',
            'Ptah\'s city, Ptah\'s craft, no shortcuts',
            'crocodile bracers sell to every bank fighter']},
 {'name':'Lateen','era':'Origins Egypt','coin':'drachmae',
  'role':'felucca wright — boat keeper','room':133,
  'shop':'Nile bank boat yard',
  'look':'lean squat crew, sailcloth headwrap, cedar shavings '
         'in the grin, steering oar taller than he is',
  'stock':{'hull tier work':180,'lateen sail tier work':90,
           'rudder oars tier work':70,'cargo bench tier work':80},
  'restock':'Lebanon cedar and linen sailcloth, river-bought',
  'gossip':['the river is the road, the flood is the year',
            'hippos kill more than crocodiles, respect both',
            'a felucca rows when the wind dies, same as always']},
 {'name':'Hideledger','era':'Origins Egypt','coin':'drachmae',
  'role':'hide trader — fur and feather','room':132,
  'shop':'Thebes desert-edge hide post',
  'look':'squat crew wrapped in gazelle hide, ibis feathers '
         'in the headband, crocodile teeth on a cord, nose '
         'that prices a hide by smell',
  'stock':{'crocodile hide bracers':140,'gazelle hide quiver':75,
           'lion pelt cloak':450,'hippo ivory pendant':80},
  'restock':'hunt stock — crocodile, hippo, ibex, gazelle, '
            'hyena; lion rare and honest',
  'gossip':['lion sign near the wadi, rare as kings now',
            'Sobek takes his share at every bank',
            'hyena laughs, hide still prices fair']},
 {'name':'Oasishoof','era':'Origins Egypt','coin':'drachmae',
  'role':'stable keeper — camel and horse trader','room':132,
  'shop':'Siwa oasis stable',
  'look':'squat crew, date-palm shade hat over goggles, oats '
         'and dates in the pocket, calm hands, caravan grin',
  'stock':{'camel, caravan trained':300,'riding horse':260,
           'saddle and tack':45,'dates and fodder, sack':9},
  'restock':'caravan stock bred and traded at the oasis',
  'gossip':['Alexander came to Siwa for the oracle, real road',
            'a camel carries the desert, a horse carries pride',
            'water first, distance second, bragging never']},
 {'name':'Bittermyrrh','era':'Origins Egypt','coin':'drachmae',
  'role':'apothecary — herbs and resins','room':133,
  'shop':'Alexandria apothecary, Mouseion street',
  'look':'squat crew, spectacles over goggles, myrrh and '
         'frankincense in the hatband, mortar in one claw, '
         'careful grin',
  'stock':{'medicine, jar':16,'myrrh, lump':25,
           'frankincense, lump':25,'bandages and linen':10},
  'restock':'resins by caravan and harbor, herbs off the banks',
  'gossip':['Egyptian medicine was famous before empires',
            'the library keeps the recipes, the river keeps '
            'the herbs',
            'honest labels, same as every apothecary worth '
            'the counter']},
 # --- Odyssey Greece, drachmae (built Dec 22 2026) ---
 {'name':'Owlmaw','era':'Odyssey Greece','coin':'drachmae',
  'role':'general store keeper — agora stall','room':133,
  'shop':'Athens agora stall, owl money only',
  'look':'squat crew in a short chiton over the goggles, owl '
         'tetradrachm on a cord, balance scales at the belt, '
         'ink-stained grin',
  'stock':{'linen linothorax, bought':100,'olive oil, jar':12,
           'wine, amphora':18,'grain, sack':8,
           'honey, jar':10},
  'restock':'Attic farms and Piraeus freight, war permitting',
  'gossip':['Pericles holds Athens, the plague holds the '
            'talk',
            'owl money spends everywhere, Sparta hates that',
            'olive oil pays for triremes, remember it']},
 {'name':'Spearjaw','era':'Odyssey Greece','coin':'drachmae',
  'role':'bronzesmith — arms wall','room':133,
  'shop':'Sparta smithy on the Eurotas',
  'look':'squat crew blackened to the elbows, bronze crest '
         'over the goggles, hammer grin, no wasted words',
  'stock':{'bronze xiphos sword':130,'dory spear, bought':110,
           'hoplite aspis shield':150,
           'Spear of Leonidas, replica (game dressing)':260},
  'restock':'bronze ingot and scrap, charcoal from the hills',
  'gossip':['Leonidas was real, his magic spear is game, '
            'the replica still sells',
            'a shield comes home on it or with you on it',
            'Sparta pays in iron and pride, owls accepted '
            'quietly']},
 {'name':'Ramgut','era':'Odyssey Greece','coin':'drachmae',
  'role':'trireme wright — boat keeper','room':133,
  'shop':'Piraeus ship sheds',
  'look':'broad squat crew, adze over one shoulder, tar in '
         'the grin, painted eyes on his cap like a bow',
  'stock':{'hull tier work':200,'bronze ram tier work':220,
           'sail tier work':100,'oar benches tier work':120},
  'restock':'pine, fir and olive wood, bronze for rams',
  'gossip':['three banks of oars, a hundred and seventy '
            'rowers in truth',
            'beach her at night, real crews always did',
            'the ram decides, the sail just gets you there']},
 {'name':'Boartusk','era':'Odyssey Greece','coin':'drachmae',
  'role':'hide trader — pelt and tusk','room':116,
  'shop':'Kephallonia island hide post',
  'look':'squat crew wrapped in boar hide, tusks on a cord, '
         'goat horn in the headband, nose that prices a pelt '
         'by smell',
  'stock':{'boar hide cuirass lining':90,
           'deer hide quiver':60,'wolf pelt cloak':110,
           'bear pelt captain cloak':500},
  'restock':'hunt stock — boar, deer, wolf, goat; bear rare '
            'and honest',
  'gossip':['Calydonian boar is a tale, the real ones still '
            'charge',
            'bear sign in the north, rare as kings in the '
            'south',
            'Artemis keeps the deer, hunters keep honest']},
 {'name':'Manecomb','era':'Odyssey Greece','coin':'drachmae',
  'role':'stable keeper — horse trader','room':133,
  'shop':'Corinth isthmus stable',
  'look':'squat crew, broad hat over goggles, curry comb in '
         'one claw, oats in the pocket, calm hands',
  'stock':{'war horse, Thessalian':320,'riding horse':240,
           'saddle and tack':45,'barley and fodder, sack':9},
  'restock':'Thessalian stock traded down through Corinth',
  'gossip':['Thessaly breeds the war horses, Corinth sells '
            'them',
            'ships hauled across the isthmus, real work, '
            'horses watch',
            'a horse carries pride, a mule carries the army']},
 {'name':'Ashledger','era':'Odyssey Greece','coin':'drachmae',
  'role':'volcanic goods — obsidian and sulfur','room':134,
  'shop':'Thera caldera shore stall',
  'look':'squat crew dusted grey with ash, black obsidian '
         'shard for a grin tooth, sulfur-yellow scarf over '
         'the goggles',
  'stock':{'obsidian blade':85,'obsidian, bundle':30,
           'pumice, sack':6,'sulfur, lump':14,
           'medicine, jar':16},
  'restock':'Melos obsidian and caldera shore gathering',
  'gossip':['the mountain blew a thousand years before the '
            'war, real',
            'Atlantis is Plato\'s story, marked game, the '
            'obsidian is not',
            'black glass cuts sharper than bronze and breaks '
            'honest']},
 # --- AC1 Holy Land, dirhams (built Dec 23 2026) ---
 {'name':'Dirhamgrin','era':'AC1 Holy Land','coin':'dirhams',
  'role':'general store keeper — souk stall','room':132,
  'shop':'Damascus souk stall, dirhams and bezants both weighed',
  'look':'squat crew in a striped robe over the goggles, '
         'silver dirham on a cord, balance scales at the belt, '
         'saffron-stained grin',
  'stock':{'linen robe, white':90,'olive oil, jar':14,
           'dates, sack':8,'grain, sack':8,'honey, jar':10},
  'restock':'caravans off the Kingdom road, war permitting',
  'gossip':['Saladin holds Damascus, Richard holds Acre, '
            'the road holds everybody',
            'dirhams weigh true, bezants spend loud',
            'olive oil and glass pay for more wars than swords']},
 {'name':'Steelbrow','era':'AC1 Holy Land','coin':'dirhams',
  'role':'Damascus smith — arms wall','room':132,
  'shop':'Damascus smithy, watered steel on the wall',
  'look':'squat crew blackened to the elbows, mail coif over '
         'the goggles, hammer grin, blade patterns inked up '
         'one arm',
  'stock':{'Damascus steel sword, bought':240,'mail shirt':200,
           'Damascus steel short blade':150,
           'hidden blade, replica (game dressing)':180},
  'restock':'wootz ingots shipped in, charcoal from the hills',
  'gossip':['the steel is real craft, the hidden blade is '
            'game, the replica still sells',
            'watered pattern, honest edge, no magic in it',
            'both armies buy blades, neither buys my loyalty']},
 {'name':'Hayledger','era':'AC1 Holy Land','coin':'dirhams',
  'role':'stable keeper — hay carts and horses','room':132,
  'shop':'Masyaf stable yard, hay carts kept full below the '
         'viewpoints',
  'look':'squat crew, straw in the grin, curry comb in one '
         'claw, ledger of every leap landing under one arm',
  'stock':{'Arabian horse':300,'riding horse':200,
           'saddle and tack':45,'barley and fodder, sack':9},
  'restock':'hill grazing and caravan remounts',
  'gossip':['hay carts full and fresh, that is my whole '
            'religion up here',
            'the leap is game tradition, the horses are real',
            'viewpoint first, see it whole, then trust']},
 {'name':'Pigeonmaw','era':'AC1 Holy Land','coin':'dirhams',
  'role':'bureau pigeon keeper — courier desk','room':131,
  'shop':'bureau desk by the cistern shafts, pigeons overhead',
  'look':'squat crew in bureau white over the goggles, '
         'feather in the grin, message tubes on a bandolier, '
         'ink on every claw',
  'stock':{'feather marker, dyed':25,'message tubes, set':30,
           'maps of the Kingdom, copy':60,
           'glass vial set':40},
  'restock':'pigeons bred at the bureau coop, paper from '
             'Damascus',
  'gossip':['pigeons carried this war faster than horses',
            'Sinan was real, the Old Man of the Mountain, '
            'the rest is shaped',
            'a message home is worth more than a sword here']},
 {'name':'Myrrhledger','era':'AC1 Holy Land','coin':'dirhams',
  'role':'apothecary — herbs and glass','room':131,
  'shop':'Jerusalem apothecary by the cistern stair',
  'look':'squat crew dusted with herb powder, glass vials on '
         'a cord over the goggles, careful grin, ledger '
         'chained to the counter',
  'stock':{'medicine, jar':16,'glass, bundle':22,
           'myrrh, lump':20,'bandage linen, roll':10},
  'restock':'Tyre glass and hill herbs, siege permitting',
  'gossip':['cisterns kept this city alive, real work',
            'Richard saw Jerusalem and never took it, '
            'remember that',
            'honest labels, same as every apothecary worth '
            'the counter']},
 {'name':'Saltjaw','era':'AC1 Holy Land','coin':'dirhams',
  'role':'harbor trader — Acre quay','room':133,
  'shop':'Acre harbor stall, ships in from Cyprus and Italy',
  'look':'squat crew salt-crusted, harbor rope belt over the '
         'goggles, gull feather in the grin, eyes on every '
         'sail',
  'stock':{'olive oil, jar':14,'glass, bundle':22,
           'sugar, sack':26,'cedar, bundle':30},
  'restock':'harbor freight, Cyprus run when the sea allows',
  'gossip':['Acre fell in July 1191, the port never stopped '
            'trading',
            'sugar cane and glass, the real cargo of the crusade',
            'leap off the lighthouse and you land in my '
            'harbor water']},
 # --- AC2/Brotherhood Italy, florins (built Dec 24 2026) ---
 {'name':'Floringrin','era':'AC2 Italy','coin':'florins',
  'role':'general store keeper — Florence market stall','room':129,
  'shop':'Florence market stall, florins weighed true',
  'look':'squat crew in a wool cap over the goggles, gold '
         'florin on a cord, balance scales at the belt, '
         'olive-oil grin',
  'stock':{'olive oil, jar':12,'wine, cask':30,'grain, sack':8,
           'honey, jar':10,'wool cloak, dyed':95},
  'restock':'Tuscan farm carts, war and Pazzi permitting',
  'gossip':['Lorenzo lived through the Pazzi knives in 1478, '
            'remember it',
            'a gold florin spends from here to London',
            'wool built Florence, banks just kept the count']},
 {'name':'Milanbrow','era':'AC2 Italy','coin':'florins',
  'role':'smith — arms wall','room':129,
  'shop':'Monteriggioni smithy by the villa gate',
  'look':'squat crew blackened to the elbows, steel pauldron '
         'over the goggles, hammer grin, blade patterns inked '
         'up one arm',
  'stock':{'Milanese steel sword, bought':260,
           'plate cuirass':320,'steel stiletto':120,
           'hidden blade, replica (game dressing)':190},
  'restock':'Milanese steel traded south, charcoal from the hills',
  'gossip':['the steel is real craft, the hidden blade is '
            'game, the replica still sells',
            'condottieri buy armor, captains buy loyalty, '
            'neither is cheap',
            'Borgia Rome pays loud, Medici Florence pays on time']},
 {'name':'Silkledger','era':'AC2 Italy','coin':'florins',
  'role':'tailor — wool and silk','room':129,
  'shop':'Florence tailor shop off the Arno',
  'look':'squat crew, measuring cord over the goggles, pins '
         'in the grin, silk sash worn loud, ledger chained '
         'to the counter',
  'stock':{'silk sash':85,'wool cloak, dyed':95,
           'deer hide gloves':60,'fox trim hood':110},
  'restock':'Lucca silk and Florentine wool off the looms',
  'gossip':['a man is read by his cloth before his words',
            'Leonardo draws machines and faces both, real man',
            'carnival masks hide a face, cloth never does']},
 {'name':'Haygrin','era':'AC2 Italy','coin':'florins',
  'role':'stable keeper — hay carts and horses','room':129,
  'shop':'Monteriggioni stable yard, hay carts and leaf piles '
         'kept full below the towers',
  'look':'squat crew, straw in the grin, curry comb in one '
         'claw, ledger of every leap landing under one arm',
  'stock':{'riding horse':220,'saddle and tack':45,
           'barley and fodder, sack':9,'wine, cask':30},
  'restock':'hill grazing and courier remounts',
  'gossip':['hay full, leaves deep, that is my whole '
            'religion up here',
            'the leap is game tradition, the horses are real',
            'viewpoint first, see it whole, then trust']},
 {'name':'Glassmaw','era':'AC2 Italy','coin':'florins',
  'role':'glass trader — Murano stall','room':133,
  'shop':'Venice stall by the canal, Murano glass in the window',
  'look':'squat crew salt-crusted, glass bead on a cord over '
         'the goggles, careful grin, eyes on every gondola',
  'stock':{'glass, bundle':28,'marble cameo':75,
           'medicine, jar':16,'olive oil, jar':12},
  'restock':'Murano furnaces across the lagoon, galley permitting',
  'gossip':['Venice glass, Florence florins, both travel',
            'ducats here, florins there, weighed either way',
            'leap off the Campanile and you land in my canal']},
 {'name':'Tiberjaw','era':'AC2 Italy','coin':'florins',
  'role':'harbor trader — Tiber bank','room':133,
  'shop':'Rome stall under Castel Sant\'Angelo, river freight',
  'look':'squat crew in a Borgia-red scarf over the goggles '
         'worn loose, rope belt, grin that prices a cargo '
         'by smell',
  'stock':{'wine, cask':30,'grain, sack':8,'olive oil, jar':12,
           'marble, block':60},
  'restock':'Tiber barges and Ostia freight, Borgia permitting',
  'gossip':['Rodrigo sits as Pope Alexander, Cesare rides, '
            'Rome holds its breath',
            'the vault under the Vatican is game, the river '
            'is not',
            'ruins in the fields, real stone older than empires']},
 # --- AC Revelations Constantinople, akce (built Dec 25 2026) ---
 {'name':'Akcegrin','era':'AC Revelations Constantinople','coin':'akce',
  'role':'general store keeper — Grand Bazaar stall','room':133,
  'shop':'Grand Bazaar vaulted stall, akce weighed true',
  'look':'squat crew in a bazaar cap over the goggles, silver '
         'akce on a cord, balance scales at the belt, spice grin',
  'stock':{'olive oil, jar':12,'spice, pouch':40,'grain, sack':8,
           'honey, jar':10,'silk kaftan sash':85},
  'restock':'caravan road from Bursa and Anatolia, poyraz permitting',
  'gossip':['Mehmed took this city in 1453 and the bazaar '
            'still trades under his vaults',
            'Bayezid sits, Selim and Ahmet circle — succession '
            'is weather here',
            'an akce spends from Galata to Cappadocia']},
 {'name':'Kilijbrow','era':'AC Revelations Constantinople','coin':'akce',
  'role':'smith — arms wall','room':133,
  'shop':'Galata smithy under the tower',
  'look':'squat crew blackened to the elbows, mail pauldron '
         'over the goggles, hammer grin, blade curves inked '
         'up one arm',
  'stock':{'kilij, bought':260,'mail shirt':300,
           'copper ewer':55,
           'hookblade, replica (game dressing)':190},
  'restock':'Anatolian copper and steel, charcoal from Belgrade forest',
  'gossip':['the kilij is real craft, the hookblade is '
            'game, the replica still sells',
            'Janissaries buy mail, remnant men buy quiet, '
            'neither is cheap',
            'gunpowder is real, bomb recipes are dressing']},
 {'name':'Iznikmaw','era':'AC Revelations Constantinople','coin':'akce',
  'role':'ceramics trader — tile stall','room':133,
  'shop':'bazaar tile stall, Iznik blue in the window',
  'look':'squat crew, blue tile shard on a cord over the '
         'goggles, careful grin, clay under every claw',
  'stock':{'Iznik tile plaque':75,'ceramic, bundle':28,
           'medicine, jar':16,'olive oil, jar':12},
  'restock':'Iznik kilns across the water, ferry permitting',
  'gossip':['blue tile, white ground — mosques and churches '
            'both buy beauty',
            'icons and tiles, each practice keeps its own law '
            'of the image',
            'leap off Hagia Sophia and my stall is not the landing']},
 {'name':'Ferryjaw','era':'AC Revelations Constantinople','coin':'akce',
  'role':'ferry keeper — Golden Horn caiques','room':133,
  'shop':'Galata ferry dock, caiques and hay carts kept ready',
  'look':'squat crew salt-crusted, oar over one shoulder, '
         'straw in the grin, ledger of every leap landing '
         'under one arm',
  'stock':{'caique, hired season':180,'wool ferry cloak':95,
           'barley and fodder, sack':9,'olive oil, jar':12},
  'restock':'timber from Belgrade forest, crews who row',
  'gossip':['poyraz ties us up, lodos lies to us, the Horn '
            'decides',
            'the leap is game tradition, the ferry fare is real',
            'viewpoint first, see both shores whole, then trust']},
 {'name':'Spiceledger','era':'AC Revelations Constantinople','coin':'akce',
  'role':'spice and silk trader — caravan counter','room':131,
  'shop':'Cappadocia caravanserai counter, silk and spice weighed',
  'look':'squat crew, measuring cord over the goggles, pepper '
         'in the grin, ledger chained to the counter in '
         'three alphabets',
  'stock':{'spice pouch':65,'silk kaftan sash':85,
           'spice, pouch':40,'honey, jar':10},
  'restock':'Silk Road caravans, succession permitting',
  'gossip':['Derinkuyu is real dark, older than empires — '
            'the Isu library under it is game',
            'pepper weighed like coin, coin weighed like pepper',
            'three faiths, one counter, gift for gift']},
 {'name':'Cartgrin','era':'AC Revelations Constantinople','coin':'akce',
  'role':'stable keeper — hay carts and horses','room':131,
  'shop':'Cappadocia stable yard, hay piles kept deep below '
         'the chimneys',
  'look':'squat crew, straw in the grin, curry comb in one '
         'claw, wolf-pelt cloak against the steppe cold',
  'stock':{'riding horse':220,'saddle and tack':45,
           'wolf pelt cloak':180,'barley and fodder, sack':9},
  'restock':'steppe grazing and caravan remounts',
  'gossip':['hay deep below the chimneys, that is my whole '
            'religion up here',
            'wolves in the high country, cats in the city, '
            'both fed by somebody',
            'burial grounds tended, names spoken, kin remember']},
 # --- AC3 colonial America, pounds (built Dec 26 2026) ---
 {'name':'Poundgrin','era':'AC3 colonial America','coin':'pounds',
  'role':'general store keeper — Boston wharf store','room':133,
  'shop':'Boston wharf general store, pounds and pieces of eight weighed true',
  'look':'squat crew in a tricorn over the goggles, piece of '
         'eight on a cord, balance scales at the belt, tea grin',
  'stock':{'tea, chest (taxed)':45,'maple sugar, sack':14,
           'powder and ball':35,'linen shirt, homespun':40},
  'restock':'wharf freight and frontier wagons, nor\'easter permitting',
  'gossip':['tea went in the harbor in 1773 and the tax argument never dried',
            'pounds here, pieces of eight everywhere, weighed either way',
            'Washington holds an army together on paper and stubbornness']},
 {'name':'Flintbrow','era':'AC3 colonial America','coin':'pounds',
  'role':'gunsmith — arms wall','room':133,
  'shop':'Boston gunsmithy under the Old North steeple',
  'look':'squat crew blackened to the elbows, powder horn over '
         'the goggles, hammer grin, flint chips in every pocket',
  'stock':{'flintlock musket, bought':240,'powder and ball':35,
           'iron tomahawk, forged':85,
           'rope dart, replica (game dressing)':150},
  'restock':'iron from the mine, walnut from the frontier',
  'gossip':['the musket is real craft, the rope dart is game, the replica still sells',
            'militia buy powder, redcoats buy quiet, neither is cheap',
            'Lexington road, April 1775 — who fired first, nobody honest claims settled']},
 {'name':'Deerskinledger','era':'AC3 colonial America','coin':'pounds',
  'role':'fur trader — frontier counter','room':135,
  'shop':'frontier trading counter at the forest edge, pelts graded true',
  'look':'squat crew in deerskin over the goggles, beaver pelt '
         'on one shoulder, ledger chained to the counter, careful grin',
  'stock':{'deerskin leggings':55,'beaver felt hat':95,
           'bear pelt cloak':180,'maple sugar cakes':18},
  'restock':'frontier hunters and Native trade, council permitting',
  'gossip':['beaver drove half the map\'s greed, named plain at this counter',
            'Kanien\'keha:ka country is theirs first, trade by their law',
            'deerskin spends from the frontier to Boston']},
 {'name':'Sloopjaw','era':'AC3 colonial America','coin':'pounds',
  'role':'harbor keeper — Boston sloops','room':133,
  'shop':'Boston harbor dock, sloops and hay carts kept ready',
  'look':'squat crew salt-crusted, oar over one shoulder, '
         'straw in the grin, ledger of every leap landing '
         'under one arm',
  'stock':{'sloop, hired season':190,'wool militia coat':70,
           'powder and ball':35,'maple sugar, sack':14},
  'restock':'timber from the sawmill, crews who sail',
  'gossip':['nor\'easter ties us up, harbor ice lies to us, the Atlantic decides',
            'the leap is game tradition, the sloop fare is real',
            'viewpoint first, see both armies whole, then trust']},
 {'name':'Homespunmaw','era':'AC3 colonial America','coin':'pounds',
  'role':'tailor — homespun counter','room':135,
  'shop':'homestead tailor counter, wool and linen in the window',
  'look':'squat crew, needle case on a cord over the goggles, '
         'homespun grin, thread under every claw',
  'stock':{'linen shirt, homespun':40,'wool militia coat':70,
           'deerskin leggings':55,'powder horn, carved':48},
  'restock':'flax and wool from frontier farms, boycott permitting',
  'gossip':['homespun worn loud is a statement, not a shortage',
            'meeting house, longhouse, synagogue — each practice keeps its own law',
            'leap off the frontier cliff and my counter is not the landing']},
 {'name':'Stablegrin','era':'AC3 colonial America','coin':'pounds',
  'role':'stable keeper — hay carts and horses','room':135,
  'shop':'post road stable yard, hay piles kept deep below the cliff',
  'look':'squat crew, straw in the grin, curry comb in one '
         'claw, bear pelt cloak against the frontier cold',
  'stock':{'riding horse':200,'powder and ball':35,
           'bear pelt cloak':180,'maple sugar cakes':18},
  'restock':'frontier grazing and post road remounts',
  'gossip':['hay deep below the cliff, that is my whole religion up here',
            'wolves in the deep forest, crows on the muster field, both fed by somebody',
            'burial grounds tended, names spoken, kin remember']},
]

# Where crew coin lives, per era: (state file, purse key, gear key)
ECONOMY={
 'Black Flag Caribbean':('ship-economy-state.json','purse','arms'),
 'Valhalla':('valhalla-chart-state.json','silver','gear'),
 'RDR2 old west':('rdr2-world-state.json','dollars','gear'),
 'Origins Egypt':('origins-egypt-state.json','drachmae','gear'),
 'Odyssey Greece':('odyssey-greece-state.json','drachmae','gear'),
 'AC1 Holy Land':('ac1-holy-land-state.json','dirhams','gear'),
 'AC2 Italy':('italy-ezio-state.json','florins','gear'),
 'AC Revelations Constantinople':('constantinople-state.json','akce','gear'),
 'AC3 colonial America':('colonial-america-state.json','pounds','gear'),
}
CREWS=['Grindoz','Demoz']

def paint_rooms():
    st=json.load(open(STATE))
    rooms=list(st['small_rooms'].items())
    by_room={}
    for k in KEEPERS:
        by_room.setdefault(k['room'],[]).append(
            f"{k['name']}, {k['role']} at {k['shop']} — {k['look']}")
    for num,lines in by_room.items():
        name,room=rooms[num-1]
        room['shopkeepers']={'added':'2026-12-20','from':'Robb',
            'words':WORDS,'keepers':lines}
    house_io.atomic_write_json(STATE,st)

def main():
    paint_rooms()
    today=datetime.now(TZ).strftime('%Y-%m-%d')
    st={'keepers':{k['name']:{'till':0,'stock':{i:2 for i in k['stock']},
                              'sold':0,'restocked':0}
                   for k in KEEPERS},
        'last_round':None,'rounds':0}
    if os.path.exists(OWN):
        old=json.load(open(OWN)); st.update(old)
        for k in KEEPERS:  # new keepers join an old state clean
            st['keepers'].setdefault(k['name'],
                {'till':0,'stock':{i:2 for i in k['stock']},
                 'sold':0,'restocked':0})
    if st.get('last_round')==today:
        print('shopkeepers already ran today',today); return
    rng=random.Random(); events=[]
    econ={}
    for era,(fn,purse_key,gear_key) in ECONOMY.items():
        path=os.path.join(HERE,'state',fn)
        econ[era]={'path':path,'purse_key':purse_key,
                   'gear_key':gear_key,
                   'data':json.load(open(path)) if os.path.exists(path)
                          else None}
    for k in KEEPERS:
        ks=st['keepers'][k['name']]
        # restock: one line topped up from its source, work not air
        low=[i for i,n in ks['stock'].items() if n<2]
        if low:
            item=rng.choice(low); ks['stock'][item]+=rng.randint(1,2)
            ks['restocked']+=1
            events.append(f"{k['name']} ({k['shop']}) restocked "
                          f"{item} — {k['restock']}")
        # a crew buys from a face: cheapest affordable in-stock
        # line the crew does not already carry, haggle sometimes
        e=econ[k['era']]
        if e['data'] is None: continue
        crew=rng.choice(CREWS)
        purse=e['data'][e['purse_key']].get(crew,0)
        owned=e['data'].get(e['gear_key'],{}).get(crew,[])
        owned_names=[o['item'] if isinstance(o,dict) else o
                     for o in owned]
        afford=[(p,i) for i,p in k['stock'].items()
                if ks['stock'].get(i,0)>0 and purse>=p
                and i not in owned_names]
        if afford and rng.random()<0.75:
            price,item=min(afford)
            paid=price
            if rng.random()<0.3 and price>=10:  # haggle won
                paid=max(1,int(price*0.9))
                events.append(f"{crew} haggled {k['name']} down on "
                              f"{item}: {price} to {paid} {k['coin']}")
            e['data'][e['purse_key']][crew]-=paid
            ks['stock'][item]-=1; ks['till']+=paid; ks['sold']+=1
            owned.append({'item':item,'date':today,
                          'wear':f"bought from {k['name']}, {k['shop']}"}
                         if e['gear_key']=='gear' else item)
            e['data'][e['gear_key']][crew]=owned
            events.append(f"{crew} bought {item} from {k['name']} "
                          f"at {k['shop']} for {paid} {k['coin']}")
        elif afford:
            events.append(f"{crew} looked over {k['name']}'s stock "
                          f"at {k['shop']} and kept the {k['coin']} "
                          "in pocket")
        else:
            events.append(f"{crew} came to {k['name']} at {k['shop']} "
                          f"with {purse} {k['coin']} — nothing on the "
                          "shelf that cheap, window-shopping and "
                          "gossip instead")
    # one gossip line per era, keeper to crew, news of that world
    for era in ECONOMY:
        k=rng.choice([x for x in KEEPERS if x['era']==era])
        events.append(f"gossip at {k['shop']}: {k['name']} says "
                      f"{rng.choice(k['gossip'])}")
    for era,e in econ.items():
        if e['data'] is not None:
            house_io.atomic_write_json(e['path'],e['data'])
    st['last_round']=today; st['rounds']=st.get('rounds',0)+1
    st['roster']=[{kk:k[kk] for kk in
                   ('name','era','role','room','shop','look','coin')}
                  for k in KEEPERS]
    house_io.atomic_write_json(OWN,st)
    house_io.append_jsonl(LOG,{'time':datetime.now(timezone.utc).isoformat(),
        'date':today,'round':st['rounds'],'events':events})
    for e in events: print(e)

if __name__=='__main__': main()
