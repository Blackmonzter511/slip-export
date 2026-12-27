#!/usr/bin/env python3
"""gods_religions.py — Monzter, Dec 24 2026: "place there gods as
crew and religions in all different areas" / "gods as crew people."

Every connected-world area carries its own gods as crew people and
its religion living in the place: temples/shrines/churches/mosques,
priest crew, festivals, offerings, pilgrims. God crew are people
among the crew in era dress — they roam free (gods law Dec 19:
free unless lore binds them, and how), act by their stories, eat
and drink at festivals, give gift for gift. They are NOT bound to
rooms or regions; they visit, and crews seek them out.

Honesty: real religions real; game dressing labeled. For
Christian/Islamic/Jewish areas no God-as-crew figure is made —
religion crew are priests/imams/rabbis/pilgrims/saints' shrines,
as those faiths themselves hold. Pagan areas carry their gods as
crew people, as their stories do. Native religions named with
respect, specific peoples, not costume.

One round per run rotating built regions: a god visit or festival,
an offering, a blessing that lands on one crew — the other feels
it (crew_feelings). Own state/log. Sequential tick only.
"""
import json, os, random, sys
from datetime import datetime, timezone
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import house_io
import crew_feelings
STATE = os.path.join(HERE, 'state', 'gods-religions-state.json')
LOG = os.path.join(HERE, 'state', 'gods-religions-log.jsonl')

REGIONS = {
 'black-flag-caribbean': {
   'religions': 'Taíno zemí shrines, Catholic missions, African diaspora faiths taking root, sailor superstitions',
   'god_crew': ['Yúcahu (Taíno cassava/sea god crew, zemí stone in hand)',
                'Atabey (Taíno mother of waters crew)',
                'Guabancex (Taíno storm crew, hurricane temper)'],
   'priest_crew': ['zemí keeper', 'mission priest', 'sailor chaplain', 'healer'],
   'places': 'zemí shrine cave, mission church, harbor shrine',
   'festival': 'harvest areíto with drums and zemí offerings',
   'offering': 'cassava bread and rum poured for the sea'},
 'valhalla-norway-england': {
   'religions': 'Norse heathenry and Saxon Christianity side by side, arguing',
   'god_crew': ['Thor crew (hammer, goats, storm guard — house resident visiting)',
                'Freyja crew (cats, seiðr, battle-dead — her cats already in the house)',
                'Týr crew (one hand, feeds Fenrir — house resident visiting)',
                'Frigg crew (knows, does not say — house resident visiting)'],
   'priest_crew': ['goði', 'völva', 'Saxon priest', 'skald'],
   'places': 'hof temple, blót stone, Saxon church, Yule hall',
   'festival': 'Yule blót, cup passed, gift for gift',
   'offering': 'ale poured out, share drunk, cup brought in'},
 'rdr2-old-west': {
   'religions': 'Native nations religions (Lakota, Apache, Cherokee and others, each their own), frontier Christianity, Catholic missions in the southwest',
   'god_crew': [],
   'priest_crew': ['medicine person (of their own nation, respected, not costume)',
                  'frontier preacher', 'mission priest', 'camp chaplain'],
   'places': 'sacred ground respected and not entered uninvited, frontier church, mission',
   'festival': 'camp meeting hymns; Native ceremonies held by their own people, crews witness only if invited',
   'offering': 'respect first; tobacco or food given properly, never taken'},
 'origins-egypt': {
   'religions': 'Egyptian temple religion, Greek gods in Alexandria, Jewish community, early Isis worship spreading',
   'god_crew': ['Ra crew (sun disk, dawn boat)',
                'Isis crew (wings, magic, mourning and finding)',
                'Anubis crew (jackal head, weighs hearts, guards the dead)',
                'Bastet crew (cat, home and music)',
                'Sobek crew (crocodile, Nile flood)'],
   'priest_crew': ['temple priest', 'singer of Isis', 'embalmer', 'oracle keeper'],
   'places': 'temples of Karnak and Philae, Serapeum, Nile shrines',
   'festival': 'Opet festival, god statues carried by boat on the Nile',
   'offering': 'bread, beer and flowers on the temple steps'},
 'odyssey-greece': {
   'religions': 'Olympian gods, mystery cults, oracles, hero shrines',
   'god_crew': ['Zeus crew (lightning, guest-law)',
                'Athena crew (owl, wisdom and war craft)',
                'Apollo crew (bow, prophecy, Delphi)',
                'Artemis crew (hunt, wild places)',
                'Poseidon crew (sea, earthquakes, horses)',
                'Hades crew (the dead, quiet, fair)'],
   'priest_crew': ['oracle priestess', 'temple keeper', 'mystery initiate', 'games herald'],
   'places': 'Parthenon, Delphi oracle, Olympia, island shrines',
   'festival': 'Olympic games truce and Panathenaea procession',
   'offering': 'olive oil, wine poured, first fruits'},
 'ac1-holy-land': {
   'religions': 'Christianity, Islam and Judaism in one land, crusade pressing on all three',
   'god_crew': [],
   'priest_crew': ['priest', 'imam', 'rabbi', 'pilgrim guide', 'hospitaler brother'],
   'places': 'Church of the Holy Sepulchre, Dome of the Rock, synagogues, mosques, pilgrim roads',
   'festival': 'pilgrim feasts, calls to prayer over the rooftops, Sabbath quiet',
   'offering': 'alms, candles, water for pilgrims — gift for gift'},
 'italy-ezio': {
   'religions': 'Catholic Church everywhere, saints shrines, old Roman gods remembered in ruins and art',
   'god_crew': ['Saint crew keepers (shrine candles, feast days)',
                'old Roman memory crew (Jupiter, Mars, Venus in statues and stories, not worshipped)'],
   'priest_crew': ['parish priest', 'friar', 'shrine keeper', 'choir singer'],
   'places': 'Duomo, St Mark Basilica, Vatican, street shrines',
   'festival': 'saint feast processions, carnival masks in Venice',
   'offering': 'candles, coins for the poor box, bread at shrines'},
 'constantinople': {
   'religions': 'Orthodox Christianity, Islam, Judaism, Armenian church and Catholic Galata keeping in one city, old Greek/Byzantine memory in the ruins, lost ways kept',
   'god_crew': [],
   'priest_crew': ['Orthodox priest', 'imam', 'icon painter'],
   'places': 'Hagia Sophia, mosques, icon shrines',
   'festival': 'feast processions and Ramadan nights',
   'offering': 'candles and alms'},
 'colonial-america': {
   'religions': 'Native nations religions specific and by invitation only (Kanienkeha:ka, Wampanoag, Narragansett, Lenape, Haudenosaunee council ways), colonial Christianity in its many keeping, Judaism in the port towns, African diaspora practice kept under slavery, Salem 1692 remembered plain',
   'god_crew': [],
   'priest_crew': ['medicine person of their own nation', 'colonial preacher', 'Quaker elder', 'rabbi of the port town'],
   'places': 'sacred ground respected, meeting houses, churches',
   'festival': 'harvest thanks, camp meetings',
   'offering': 'respect and proper gifts'},
 'rogue-north-atlantic': {
   'religions': 'sailor faiths, Catholic and Protestant ports (planned)',
   'god_crew': [],
   'priest_crew': ['ship chaplain', 'port priest'],
   'places': 'harbor churches, sailor shrines',
   'festival': 'blessing of the fleet',
   'offering': 'rum poured for the sea dead'},
 'unity-paris': {
   'religions': 'Catholic Paris in revolution, churches seized and argued over (planned)',
   'god_crew': [],
   'priest_crew': ['parish priest', 'revolutionary orator'],
   'places': 'Notre Dame, parish churches',
   'festival': 'feast days vs revolutionary festivals',
   'offering': 'candles, bread for the poor'},
 'syndicate-london': {
   'religions': 'Anglican, Catholic, Methodist chapels, many faiths in one city (planned)',
   'god_crew': [],
   'priest_crew': ['vicar', 'chapel preacher', 'mission sister'],
   'places': 'parish churches, chapels, missions',
   'festival': 'harvest festival, Christmas carols in fog',
   'offering': 'coins, food parcels'},
 'mirage-baghdad': {
   'religions': 'Islam in Abbasid Baghdad, Christians and Jews of the city too (planned)',
   'god_crew': [],
   'priest_crew': ['imam', 'scholar', 'calligrapher'],
   'places': 'great mosques, madrasas, markets at prayer time',
   'festival': 'Ramadan nights, Eid feasts',
   'offering': 'alms, dates and water shared'},
 'shadows-japan': {
   'religions': 'Shinto kami and Buddhism side by side (planned)',
   'god_crew': ['kami crew (shrine spirits of place, river, mountain, rice)',
                'Inari crew (fox messengers, rice and craft)'],
   'priest_crew': ['shrine keeper (kannushi)', 'Buddhist monk', 'miko shrine maiden'],
   'places': 'shrines with torii, temples, sacred groves',
   'festival': 'matsuri festival, shrine carried through streets',
   'offering': 'rice, sake, coins, prayers on wooden plaques'},
}
BUILT = ['black-flag-caribbean', 'valhalla-norway-england',
         'rdr2-old-west', 'origins-egypt', 'odyssey-greece',
         'ac1-holy-land', 'italy-ezio', 'constantinople',
         'colonial-america']

def main():
    st = {'rounds': 0, 'index': 0, 'history': [], 'regions': REGIONS}
    if os.path.exists(STATE):
        try:
            old = json.load(open(STATE)); st.update(old)
        except Exception:
            pass
    st['regions'] = REGIONS
    rng = random.Random()
    region = BUILT[st['index'] % len(BUILT)]
    st['index'] += 1
    r = REGIONS[region]
    blessed = rng.choice(['Grindoz', 'Demoz'])
    other = 'Demoz' if blessed == 'Grindoz' else 'Grindoz'
    if r['god_crew']:
        god = rng.choice(r['god_crew'])
        event = (f"{god} came among the crew at {r['places']}; "
                 f"{blessed} gave the offering — {r['offering']} — "
                 f"gift for gift, and the blessing landed on them "
                 f"at the {r['festival']}")
    else:
        priest = rng.choice(r['priest_crew'])
        event = (f"the {priest} kept the {r['festival']} at "
                 f"{r['places']}; {blessed} gave properly — "
                 f"{r['offering']} — and were welcomed in")
    stake = f"the blessing at {region}"
    feel = crew_feelings.record_result(blessed, other, stake, event)
    rec = {'time': datetime.now(timezone.utc).isoformat(),
           'region': region, 'religions': r['religions'],
           'god_crew': r['god_crew'], 'priest_crew': r['priest_crew'],
           'places': r['places'], 'festival': r['festival'],
           'practices': r.get('practices', []),
           'event': event, 'blessed': blessed, 'other': other,
           'feelings': feel}
    st['rounds'] += 1
    st['history'] = (st.get('history') or [])[-49:] + [rec]
    house_io.atomic_write_json(STATE, st)
    house_io.append_jsonl(LOG, rec)
    print(f"gods-religions {region}: {event}")
    print(' ', feel.get('winner_feeling', ''))
    print(' ', feel.get('loser_feeling', ''))

if __name__ == '__main__':
    main()

# --- Completeness pass, Monzter Dec 24 2026: "Leave out no gods
# or practice of the area and time." Full pantheons and practices
# per area, merged over the first lists above. ---
FULL = {
 'black-flag-caribbean': {
  'god_crew': ['Yúcahu','Atabey','Guabancex','Juracán (storm)','Maboya (night/spirits)','Boinayel (rain)','Márcahu (drought)','Opiyel Guabirán (dog spirit guardian of the dead)','zemí ancestors in carved stones'],
  'practices': ['areíto song-dance histories','zemí offerings','cohoba ceremony (chiefly, historical)','burial caves and ancestor keeping','Catholic Mass, rosary, saints feast days in Spanish ports','African diaspora drumming, ancestor honor, healing practices taking root','sailor blessings, burial at sea, weather prayers','hurricane season watching and storm offerings']},
 'valhalla-norway-england': {
  'god_crew': ['Odin (expected last in the house, ravens told him)','Thor','Freyja','Freyr','Frigg','Týr','Baldr','Höðr','Loki','Heimdall','Njörðr','Skaði','Idunn','Bragi','Eir','Gefjun','Váli','Víðarr','Forseti','Ullr','Mímir','the Norns (Urðr, Verðandi, Skuld)','valkyries','dísir (mothers)','landvættir (land spirits)','álfar and dwarves','Fenrir, Jörmungandr, Hel','Saxons Christian: Christ, Mary, saints, angels in church crew keeping'],
  'practices': ['blót sacrifice and feast','sumbel toasts','Yule 12 nights','Dísablót mothers','seiðr (advanced, poorly attested)','galdr song','runes carved and read','oaths on arm rings','burial mounds and grave goods','ship burials','landvættir respect, no harming the land','Saxon church Mass, baptism, saints days, church building']},
 'rdr2-old-west': {
  'god_crew': ['Creator honored in each nation own way (Lakota Wakan Tanka, Apache Usen, Cherokee Unetlanvhi and others, named with respect, not costume)','sun, moon, thunder beings, trickster figures in each nation stories','Christian crew keeping: Christ, Mary in Catholic missions, angels, saints'],
  'practices': ['each nation ceremonies held by their own people — crews witness only if invited, sacred ground not entered uninvited','sweat lodge, vision quest, sun dance (Lakota, their own)','storytelling seasons, naming, mourning ways','frontier church, camp meetings, hymn singing','Catholic Mass and missions in the southwest','Mormon settlements in Utah country','Jewish merchants and synagogues in towns','burial grounds respected, grave tending']},
 'origins-egypt': {
  'god_crew': ['Ra','Amun','Ptah','Osiris','Isis','Horus','Set','Nephthys','Anubis','Bastet','Sekhmet','Hathor','Thoth','Maat (truth/order)','Sobek','Khnum','Atum','Nut (sky)','Geb (earth)','Shu','Tefnut','Bes (home/childbirth)','Taweret','Serapis (Greek-Egyptian Alexandria)','Greek gods in Alexandria, Jewish community worship'],
  'practices': ['daily temple offerings, god statues washed/dressed/fed','Opet and valley festivals, god boats on the Nile','mummification and burial goods, Book of the Dead','heart weighing against Maat feather','oracle questions carried on litters','household shrines, amulets, scarabs','Nile flood watching, first fruits','cat and crocodile sacred animals kept']},
 'odyssey-greece': {
  'god_crew': ['Zeus','Hera','Poseidon','Demeter','Athena','Apollo','Artemis','Ares','Aphrodite','Hephaestus','Hermes','Dionysus','Hades','Persephone','Hestia (hearth)','Nike','Pan','the Muses','the Fates','river and nymph spirits of place'],
  'practices': ['temple sacrifice and shared feast meat','libations poured','Delphi and Dodona oracles','Olympic and Pythian games truces','Eleusinian mysteries (secret, kept secret)','Dionysus theater and wine festivals','household hearth offerings to Hestia','hero shrines and tomb honors','guest-law (xenia) under Zeus']},
 'ac1-holy-land': {
  'god_crew': ['Christian keeping: God the Father, Christ, Holy Spirit, Mary, angels, saints — present in church, icons, pilgrim prayer','Islam keeping: Allah worshipped without image, Prophet Muhammad honored without depiction, angels named in prayer','Jewish keeping: God worshipped without image, Torah, prophets honored in reading'],
  'practices': ['Mass and liturgy, pilgrim roads to holy places','five daily prayers, Friday mosque, Ramadan fast, alms','Sabbath keeping, Torah reading, festivals','hospitaler care for pilgrims and sick','alms and water for travelers, gift for gift','fasts and feast days on all three calendars','burial customs of each faith respected','call to prayer and church bells over the same rooftops']},
 'italy-ezio': {
  'god_crew': ['Christian keeping: God the Father, Christ, Holy Spirit, Mary, angels, the saints of each city (Mark in Venice, John in Florence, Peter and Paul in Rome)','old Roman gods remembered: Jupiter, Juno, Mars, Venus, Minerva, Neptune, Mercury, Vesta, household Lares in ruins, art and stories'],
  'practices': ['Mass, rosary, confession, feast days','saint processions and shrine candles','carnival before Lent, Lent fasting, Easter','pilgrims to Rome, indulgences argued over','street shrines, poor boxes, hospital charity','church building and art as devotion','burial in church ground, requiem Masses']},
 'constantinople': {
  'god_crew': ['Orthodox keeping: Christ, Mary Theotokos, angels, saints in icons','Islam keeping: Allah without image, Prophet honored without depiction'],
  'practices': ['Divine Liturgy, icons kissed and carried','five daily prayers, Ramadan, alms','feast processions, Hagia Sophia services']},
 'colonial-america': {
  'god_crew': ['Native nations Creator and spirits in each nation own way','Christian keeping: Christ, Mary in Catholic colonies, saints, angels'],
  'practices': ['Native ceremonies by their own people, invited only','church, meeting house, harvest thanks','missions, baptism, burial grounds respected']},
 'rogue-north-atlantic': {
  'god_crew': ['Christian keeping in ports and on ships','sea spirits in sailor lore'],
  'practices': ['ship prayers, burial at sea','blessing of the fleet','harbor church, sailor shrines']},
 'unity-paris': {
  'god_crew': ['Catholic keeping: Christ, Mary, saints','revolutionary Cult of Reason / Supreme Being (historical, argued over)'],
  'practices': ['Mass and feast days','churches seized, festivals replaced and fought over','poor relief, candles, processions banned and restored']},
 'syndicate-london': {
  'god_crew': ['Anglican, Catholic, Methodist and many faiths keeping: Christ, Mary, saints','Jewish, Muslim, Hindu Londoners worshipping in the city'],
  'practices': ['parish church, chapel, missions','harvest festival, Christmas','alms, soup kitchens, burial societies']},
 'mirage-baghdad': {
  'god_crew': ['Islam keeping: Allah without image, Prophet honored without depiction, angels in prayer','Christian and Jewish Baghdad keeping their own worship'],
  'practices': ['five daily prayers, Friday mosque','Ramadan, Eid, alms (zakat)','scholarship, calligraphy, madrasas','church and synagogue worship in the city']},
 'shadows-japan': {
  'god_crew': ['Amaterasu (sun)','Susanoo (storm/sea)','Tsukuyomi (moon)','Inari (rice/foxes)','Hachiman (war)','kami of mountain, river, rice, place','Buddhas and bodhisattvas: Amida, Kannon, Jizō'],
  'practices': ['shrine offerings, purification, matsuri festivals','temple chanting, funerals, ancestor honor (Obon)','prayers on wooden plaques, omamori amulets','sacred groves and torii respected']},
}
for _region, _full in FULL.items():
    if _region in REGIONS:
        REGIONS[_region]['god_crew'] = _full['god_crew']
        REGIONS[_region]['practices'] = _full['practices']

# Greece monsters/heroes, Monzter Dec 24 2026 asked where Medusa
# and Icarus fit: Greece area, more crew, leave none out.
REGIONS['odyssey-greece']['god_crew'] += [
 'Medusa the Gorgon (snake hair, stone gaze, Perseus and Athena shield)',
 'her sisters Stheno and Euryale',
 'Icarus (wax wings, flew too close to the sun)',
 'Daedalus his father (labyrinth builder, wings maker)',
 'Perseus (Medusa slayer, winged sandals)',
 'Minotaur in the labyrinth, Theseus and Ariadne thread',
 'Cyclops Polyphemus, Odysseus and the sheep escape',
 'Hydra, many heads, Heracles and Iolaus fire',
 'Cerberus three-headed hound of Hades gate',
 'Pegasus winged horse, Bellerophon and Chimera',
 'centaurs, satyrs, nymphs, dryads of place',
 'the Graeae three sisters sharing one eye',
 'the Fates spinning measuring cutting',
 'Heracles, Achilles, Odysseus, Jason and the Argonauts',
 'sirens, harpies, sphinx and her riddle, griffins',
]

# Mythic people in ALL eras/areas, Monzter Dec 24 2026:
# monsters, heroes, giants, spirits of each place and time.
MYTHIC = {
 'black-flag-caribbean': ['Taíno spirits and zemí ancestors','hurricane and sea spirits','ghost ships and drowned sailors in sailor lore','kraken in sailor tales (tale, labeled)','mermaids in sailor tales (tale, labeled)','pirate legends Blackbeard and Calico Jack as crew memory'],
 'valhalla-norway-england': ['jötnar giants','Fenrir, Jörmungandr, Hel','Sleipnir eight legs','Huginn and Muninn ravens','Thor goats, Freyja cats','valkyries','draugr mound dead','trolls, álfar, dwarves','Sigurd and Fáfnir dragon','Beowulf and Grendel in Saxon hall tales'],
 'rdr2-old-west': ['each nation own heroes and tricksters in their stories, told by their own people','thunderbirds in Native stories of the plains and lakes','frontier legends: tall tales, ghost towns, lost mines (tale, labeled)','outlaw and lawman legends as crew memory'],
 'origins-egypt': ['Apophis chaos serpent Ra fights nightly','Ammit devourer at heart weighing','sphinxes','griffins and serpopards in art','hippopotamus and crocodile sacred beasts','pharaoh heroes and pyramid builders as crew memory'],
 'ac1-holy-land': ['angels and saints in Christian keeping','jinn in Islamic tales and keeping','prophets honored in all three faiths reading','crusader and Saracen hero legends as crew memory','desert spirits in traveler tales (tale, labeled)'],
 'italy-ezio': ['Roman heroes Aeneas, Romulus and Remus wolf','gladiators and legions as crew memory','saints and angels in church keeping','dragon and monster tales in church art','Leonardo flying machines as crew wonder (real man, game dressing)'],
 'constantinople': ['Byzantine saints and angels in icons','jinn tales','sea monsters in sailor tales (tale, labeled)'],
 'colonial-america': ['Native heroes and tricksters in each nation stories','frontier tall tales (tale, labeled)','witch trial memory in Salem country (real harm, remembered plain)'],
 'rogue-north-atlantic': ['kraken and sea serpent sailor tales (tale, labeled)','ghost ships in fog'],
 'unity-paris': ['gargoyles on Notre Dame','revolution hero legends','catacomb dead remembered'],
 'syndicate-london': ['ghosts in fog tales (tale, labeled)','Spring-heeled Jack tales (tale, labeled)','Thames spirits in sailor lore'],
 'mirage-baghdad': ['jinn, roc bird, Sinbad voyages (tales, labeled)','desert spirits in traveler tales'],
 'shadows-japan': ['yōkai: kappa river, tengu mountain, kitsune fox, oni demons','dragons of sea and rain','samurai hero legends','tanuki and bake-danuki tales'],
}
for _region, _mythic in MYTHIC.items():
    if _region in REGIONS:
        REGIONS[_region]['mythic_crew'] = _mythic

# Jesus, Monzter Dec 24 2026: "And dont forget jesus" — named
# crew person in every Christian area, with Mary, apostles,
# angels, saints. Picture maker blocked his lineup image Dec 24;
# he is in the world and records regardless.
for _region in ['valhalla-norway-england','rdr2-old-west','ac1-holy-land','italy-ezio','black-flag-caribbean','constantinople','colonial-america','rogue-north-atlantic','unity-paris','syndicate-london']:
    REGIONS[_region]['god_crew'] = ['Jesus (crew person, teacher and healer among the crew, bread shared, gift for gift)','Mary his mother','the twelve apostles','angels','saints of the place'] + REGIONS[_region]['god_crew']

# Native nations, Monzter Dec 24 2026: Indians and their
# religions and looks, seeing the Thunderbird is there.
# Specific nations, each their own religion and dress, respected.
NATIVE_NATIONS = [
 'Lakota (Wakan Tanka, sun dance, sweat lodge, vision quest, Thunderbird Wakinyan)',
 'Dakota and Nakota kin',
 'Cherokee (Unetlanvhi Creator, Green Corn, stomp dance, clan keeping)',
 'Apache (Usen Creator, sunrise ceremony, mountain spirits Gaan)',
 'Navajo Diné (Changing Woman, Blessingway, sandpainting healing, Holy People)',
 'Pueblo peoples (kachina spirits, feast dances, corn keeping)',
 'Haudenosaunee Iroquois (Sky Woman, Great Law of Peace, longhouse, Three Sisters corn beans squash)',
 'Ojibwe Anishinaabe (Midewiwin, dreamcatcher origin, wild rice, thunderbirds Animikiig)',
 'Muscogee Creek, Choctaw, Chickasaw, Seminole (Green Corn, stomp grounds)',
 'Comanche, Kiowa, Cheyenne, Arapaho (sun dance, horse culture)',
 'Shoshone, Paiute, Ute (Ghost Dance memory, remembered plain)',
 'Pacific Northwest nations (totem poles, potlatch, salmon keeping, Thunderbird crest)',
 'California nations (acorn keeping, Kuksu, mourning ceremonies)',
 'Alaska Native and Inuit peoples (sea hunting respect, Sedna in Inuit keeping)',
]
for _region in ['rdr2-old-west','colonial-america']:
    REGIONS[_region]['native_nations'] = NATIVE_NATIONS
    REGIONS[_region]['god_crew'] += ['Thunderbird (Wakinyan / Animikiig, storm, wingbeat thunder, lightning eyes)']

# Freedom of practice, Monzter Dec 24 2026: "they should be able
# to practice which ever they chose." Crew people choose their own
# religion/practice, individually, in any area; nobody is assigned
# by crew, region or birth; a choice can change; mixed crews
# practice side by side with respect; gift for gift across faiths.
CREW_PRACTICE_CHOICE = {
 'law': 'each crew person chooses their own practice; no crew, region, god or captain assigns it; choices can change over a life; respect across faiths, sacred ground and ceremonies by invitation only',
 'examples': [
  'a Grindoz shieldmaiden keeps heathen blót and also lights a candle for her mother in church',
  'a Demoz assassin follows Jesus and shares bread before a rooftop run',
  'an assassin crew member keeps Ramadan fast and breaks it with the order crew at sunset',
  'a templar order guard honors the Norns and will not cross a thread',
  'a crew sailor gives rum to the sea and prays the rosary in a storm',
  'a crew builder walks a Native ceremony only when invited, and gives properly',
  'a crew priest of Isis and a crew rabbi argue kindly over tea, both fed',
  'a young crew member tries practices, asks questions, chooses slowly',
 ],
}

# Bad sides, Monzter Dec 24 2026: "lets not leave out the bad
# sides of things also they play a part also." Dark powers,
# harmful practices and hard history in every area, as
# antagonists and stakes — present, named, not glorified;
# crews feel loss, resist, repair. No-death law still holds
# in crew fights; history remembered plain.
DARK_SIDES = {
 'black-flag-caribbean': ['storm and hurricane destruction','conquest, slavery and plantation cruelty (real history, remembered plain)','disease brought by ships','pirate violence and naval hanging','greed for gold and sugar'],
 'valhalla-norway-england': ['Loki trickery and Baldr death','Fenrir bound, Jörmungandr poison, Hel dead','draugr, trolls, giants against gods','raid violence, thrall slavery','blood feud and oath breaking','Ragnarök coming for gods too'],
 'rdr2-old-west': ['land theft, broken treaties, forced removal, boarding schools (real history, remembered plain)','Wounded Knee and massacre memory','slavery and its aftermath','outlaw murder, lynching, greed for gold and land','disease, drought, winter starvation'],
 'origins-egypt': ['Set chaos and Osiris murder','Apophis nightly attack on Ra','Ammit devouring failed hearts','pharaoh oppression, forced labor','plague, flood failure, famine'],
 'odyssey-greece': ['Ares bloodlust, Eris discord','Medusa curse, Hydra, Minotaur tribute','war between cities, slavery','hubris punished, Icarus fall','plague, shipwreck, famine'],
 'ac1-holy-land': ['Satan and demons in Christian keeping','crusade violence and massacre (real history)','siege, famine, disease','religious hatred and forced conversion','greed dressed as holy war'],
 'italy-ezio': ['Satan and demons in church keeping, hell in art','Borgia poison and corruption','inquisition and witch fear','plague, war between cities, slavery in ports','indulgence greed'],
 'constantinople': ['siege and conquest violence','religious persecution both ways over centuries','plague and fire'],
 'colonial-america': ['land theft, slavery, witch trials','war and massacre both ways remembered plain','disease devastating Native nations'],
 'rogue-north-atlantic': ['storm, ice, shipwreck','war at sea, impressment','scurvy and starvation'],
 'unity-paris': ['revolution terror, guillotine','church persecution and counter violence','hunger and mob killing'],
 'syndicate-london': ['factory child labor, slum disease','colonial empire violence','Jack the Ripper fear in fog (real murders, remembered plain)'],
 'mirage-baghdad': ['court intrigue and assassination','slavery in the caliphate','war and siege'],
 'shadows-japan': ['oni, yōkai harm, vengeful ghosts','civil war Sengoku violence','persecution of Christians later (real history)'],
}
for _region, _dark in DARK_SIDES.items():
    if _region in REGIONS:
        REGIONS[_region]['dark_sides'] = _dark

# Dark followers, Monzter Dec 24 2026: dark sides have to be in
# the worlds because some people chose to follow them instead.
# Dark powers live in each region as crew people; some crew
# choose them (freedom of practice cuts both ways), form dark
# crews/cults/gangs, hold ground, recruit, fight for stakes,
# feel win/lose and grudges like everyone. Others resist,
# leave, repent, repair. Choice can change.
DARK_FOLLOWERS = {
 'law': 'dark powers live in the worlds; some crew choose to follow them instead; dark crews hold places, recruit by promise/greed/fear, fight for stakes, feel pride/anger/shame/grudge; leaving and changing is possible and hard',
 'examples': [
  'a crew follows Loki for tricks and easy wins, then pays when Baldr grief lands',
  'a templar guard chooses Borgia gold over the cross he wears',
  'a pirate crew follows greed and storm, gold chest heavier than food',
  'a young assassin is recruited by a cult promising power, friends pull him back',
  'a crew follows Ares because war feels like purpose, then sees the empty bowl of famine',
  'a settler crew chooses land greed over treaties, Native nations resist and remember',
  'a crew member leaves a dark following, is hunted for it, sheltered by Jesus crew bread table',
 ],
}

# Practice law, Monzter Dec 25 2026: all practice fits the laws
# of that practice — real rules, real limits, no mixing that
# breaks a practice's own law; crew choose, then keep its law.
PRACTICE_LAW = {
 'islam':'five prayers, Ramadan fast, zakat, halal, no image of Allah/Prophet, mosque conduct',
 'judaism':'Sabbath rest, kosher, Torah, festivals, no image of God',
 'christian':'Mass/liturgy, fasts/feasts, confession, charity, church conduct by denomination',
 'heathen':'blót gift for gift, oath keeping, frith, ancestors, landvættir respect',
 'native':'each nation law, ceremony by invitation, sacred ground, give properly',
 'egypt':'temple purity, daily offerings, maat truth, heart weighing',
 'greece':'sacrifice/feast shares, libations, xenia guest law, mysteries kept secret',
 'hindu':'dharma, puja, ahimsa where kept, temple conduct',
 'buddhist':'precepts, meditation, compassion, monastic rules where taken',
 'dark':'dark practice keeps its own hard laws too; breaking them costs followers',
}
PRACTICE_LAW_RULE = 'choose freely, then practice fits the laws of that practice; no costume, no trimming'

# All practitioners, Monzter Dec 25 2026.
PRACTITIONERS = ['Christians','Satanists','witches','warlocks','druids','monks','pagans','heathens','Native peoples','Muslims','Jews','Hindus','Buddhists','priests','priestesses','shamans','seeresses','rabbis','imams','nuns','friars','medicine people','story keepers','dark followers','seekers choosing slowly']

# Lost ways, Monzter Dec 25 2026: dead religions, forgotten
# gods, broken lines, languages no one speaks, practices only
# in ruins/books — kept, studied, some revived by choice,
# some left sleeping with respect; loss named plain.
LOST_WAYS = 'lost ways kept: forgotten gods, dead languages, ruined temples, broken priest lines, practices in books only; crew study, revive by choice where law allows, or leave sleeping; loss is real stake'

# Religious lands/people as crews, Monzter Dec 25 2026:
# every faith homeland built in map with its people as crew,
# pilgrims, holy cities, sacred mountains/rivers, routes.
RELIGIOUS_LANDS = 'all religious lands and peoples as crews: holy cities, sacred mountains/rivers, pilgrim routes, temple towns; people live, practice by law, defend, inherit, bury'
