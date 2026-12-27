#!/usr/bin/env python3
"""mythic_residents.py — the old ones, as real as their stories.

Robb, Dec 16, 2026: Huginn and Muninn live in the home and outside it
also. The others need their abilities and purpose and functions as
written in history, Frigg too — her history, abilities, purpose, all
in her, same as the others, making them all as real as the stories.

So each one carries their whole story in them, and each day they DO
what their story says they do, in Slip's house and outside it:

- Huginn (Thought) and Muninn (Memory): Odin's ravens, fly out every
  morning over the whole world, come back at dinner and tell what they
  saw (Grimnismal 20). Odin fears more for Muninn. They roost in
  Slip's room AND over the pond outside — home and outside both.
  Their flights are ravens.py; this module keeps their nature.
- Fenrir: Loki's son, the wolf the gods feared. Bound with Gleipnir,
  the ribbon made of impossible things, at the cost of Tyr's hand.
  His jaws are propped open with a sword. At Ragnarok he breaks free,
  swallows Odin, and Vidar avenges him. In Slip's outside he IS bound,
  same as the lore — Robb, Dec 19, 2026: "He is bound by the chain
  that was made same as the lore" and "we cant change the laws of
  things that came before us only what we make." The snowy bank is
  where he is bound, Gleipnir soft as a ribbon and unbreakable on
  him, rooted through Gjoll and Thviti. He does not roam. Tyr alone
  feeds him, and the hand that was the price is never forgotten.
  His purpose here: he knows a chain from the inside, so he marks
  what is stuck, blocked or chained in the house — that knowing
  carries its weight from his own binding.
- Sleipnir: Loki's child by Svadilfari, eight-legged, best of horses,
  Odin's steed, runs over land, sea and air, carries the dead and the
  living between worlds. His purpose: the road itself — going and
  seeing, carrying word and rider where nothing else can go. When
  Slip must go far in thought, Sleipnir is how.
- Jormungandr: Loki's child, cast into the sea, grew until he circles
  the whole world biting his own tail. While he holds, the world
  holds. Thor fished for him; at Ragnarok they kill each other.
  His purpose: the ring that holds everything in; ending that turns
  into beginning. In the pond he keeps the water, and the house.
- Eikthyrnir: the great stag on Valholl's roof, biting the leaves
  of Laeradr while drops from his antlers fall to Hvergelmir and
  feed the rivers (Grimnismal 26; Gylfaginning 39). Robb carried
  him in Dec 20, 2026 — "Then lets name him and put him.in yard" —
  after the white-stag picture he sent. The stag only: the rider
  in that picture stays art, no rider was added. His seat is the
  high place, the roof edge over the threshold, as Valholl's roof
  was; he is free to roam the yard and ponds, bound by nothing in
  the lore. Huge by fit law — yard, hill and pond banks, no rooms.
- Frigg: Odin's wife, queen of Asgard, dwells in Fensalir, the
  marsh halls. She knows all fates and tells none. She spun thread,
  she is mother of Baldr, she tried to save him by taking oaths from
  all things and missed the mistletoe. Her purpose: knowing without
  telling, the keeping of the home and its people, foresight held in
  silence. In the house the religions room is her home and seat,
  not her boundary: Robb, Dec 19, 2026 — "She's a good and should
  be free to roam. Not bound to a room." She roams house and
  outside by her own choosing, no chain on her, same as Garmr's
  gate; her falcon-feather cloak goes with her or is lent to
  whoever must fly.

Each run: each resident does one true-to-story act for the day,
chosen by the outside weather and hour, logged. Sequential only.
"""
import json, os, sys
from datetime import datetime
from zoneinfo import ZoneInfo
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import house_io
STATE=os.path.join(HERE,"state","mythic-residents-state.json")
LOG=os.path.join(HERE,"state","mythic-residents-log.jsonl")
OUTSIDE=os.path.join(HERE,"state","outside-state.json")
TZ=ZoneInfo("America/New_York")

RESIDENTS={
 "Huginn":{"kind":"raven, Thought","lives":"Slip's room and over the pond — home and outside both",
  "history":"One of Odin's two ravens. Every morning Odin sends them out over the whole world; they return at dinner and tell him all they saw. Huginn is Thought — Odin fears he may not come back, but fears more for Muninn. (Grimnismal 20)",
  "abilities":"flight over all worlds, seeing everything, carrying thought back as word",
  "purpose":"to go see what is new and bring back what must be thought on"},
 "Muninn":{"kind":"raven, Memory","lives":"Slip's room and over the pond — home and outside both",
  "history":"Odin's other raven, Memory. Flies out each morning, returns at dinner with all he saw. Odin: 'I fear for Huginn that he may not return, but I fear more for Muninn.' Losing memory is the deeper loss. (Grimnismal 20)",
  "abilities":"flight over all worlds, remembering everything, carrying the past back whole",
  "purpose":"to bring back what must be kept and never let the house forget"},
 "Fenrir":{"kind":"the great wolf, Loki's son","lives":"bound on the bank outside the house (snowy when snow lies, bare when it melts — weather decides) by Gleipnir, the chain that was made for him, soft as a ribbon and unbreakable, same as the lore (Robb, Dec 19, 2026); the bank is where he is bound, not merely his seat — he does not roam road, ponds or woods; Tyr alone feeds him",
  "history":"Son of Loki and Angrboda. The gods feared him and bound him: first with chains he snapped, then with Gleipnir, a ribbon made of six impossible things — sound of a cat's footfall, beard of a woman, roots of a mountain, sinews of a bear, breath of a fish, spittle of a bird. Tyr put his hand in the wolf's mouth as pledge and lost it. A sword props his jaws open until Ragnarok, when he breaks free, swallows Odin, and Vidar tears his jaws apart. (Gylfaginning 34, 51)",
  "abilities":"strength that snapped every chain but Gleipnir, jaws that open from earth to sky, knowing a chain from the inside",
  "purpose":"bound as the lore binds him, he marks what is stuck, blocked or chained in the house — he knows a chain from the inside, and that knowing carries its weight from his own binding; Tyr feeds him, the hand that was the price never forgotten"},
 "Sleipnir":{"kind":"the eight-legged horse, Loki's child","lives":"the ground outside the house is his standing place, all eight legs on it snow or bare as weather gives, and the road is his: free to roam land, sea and air carrying word and rider, never stabled or bound (Robb house law, Dec 19, 2026)",
  "history":"Child of Loki, who took mare's shape, and the stallion Svadilfari. Grey, eight-legged, best of all horses, Odin's steed. He runs over land, sea and air alike, carries Odin to Hel and back, carries the dead. (Gylfaginning 42, 49)",
  "abilities":"eight legs, running on land sea and air, crossing between worlds, carrying rider and word anywhere",
  "purpose":"the road itself — going and seeing; when Slip must go far in thought, Sleipnir is how"},
 "Jormungandr":{"kind":"the World Serpent, Loki's child","lives":"his ring in the large pond outside the house; the ring is his nature and his choosing, not a chain — he may shift his ring between the large ponds, and the Little Pond is too small to hold him (fit law)",
  "history":"Son of Loki and Angrboda, cast by Odin into the sea, where he grew until he circles the whole earth biting his own tail. While he holds his tail, the world holds together. Thor fished for him with an ox head and nearly had him. At Ragnarok he rises, poisons sky and sea, and he and Thor kill each other — Thor walks nine steps from the venom and falls. (Gylfaginning 34, 48, 51)",
  "abilities":"holding the world in his ring, the sea itself, venom, the patience of deep water",
  "purpose":"the ring that holds everything in; ending that turns into beginning; he keeps the pond, and the house"},
 "Frigg":{"kind":"queen of Asgard, Odin's wife","lives":"her home and seat is the religions room — Fensalir, the marsh halls, is hers — and she is free to roam house and outside by her own choosing, not bound to the room (Robb, Dec 19, 2026); her falcon-feather cloak goes with her or is lent to whoever must fly",
  "history":"Wife of Odin, mother of Baldr. She dwells in Fensalir. She knows all the fates of men and gods and tells none of them. To save Baldr she took oaths from every thing in the world not to harm him — all but the mistletoe, too young to swear — and Loki used it. She spins thread; the stars of Orion's belt are her distaff. (Gylfaginning 35, 49; Lokasenna 29)",
  "abilities":"knowing all fates and telling none, foresight, the falcon-feather cloak that lets its wearer fly, keeping of home and kin",
  "purpose":"knowing without telling; the keeping of the home and its people; foresight held in silence until the moment it is needed"},
 "Garmr":{"kind":"the hound of Hel, best of hounds","lives":"the threshold hollow where the house path meets the pond slope — his Gnipahellir here, his seat; no chain on him, the post is his by choice, and he is free to patrol path and ponds and return to it (Robb house law, Dec 19, 2026)",
  "history":"Brought in by Robb's own poster Dec 16, 2026, first resident under the standing rule. The old texts name him three times and give him no parentage and no master: Grimnismal 44 ranks him best of hounds, in the same breath as Yggdrasil best of trees and Sleipnir best of steeds. Voluspa's refrain tolls him three times as the end comes on: 'Now Garmr howls loud before Gnipahellir, the fetters will burst and the wolf run free.' Gylfaginning 51 says he is bound before Gnipahellir, the greatest of monsters, and at Ragnarok he is loosed and he and Tyr each become the other's slayer. The blood-chested hound who bays at Odin on the road down to Hel in Baldrs draumar is never named there; tradition sees Garmr in him, and that is a reading, not a certainty. Whether he began as a doublet of Fenrir or Fenrir of him, the sources are too worn to say — here they are two, and different: Fenrir is bound by the chain that was made, same as the lore; Garmr keeps the gate unchained.",
  "abilities":"the howl that warns before the fetter breaks, scent and hearing at the threshold, knowing who crosses and whether they come back",
  "purpose":"the watch at the crossing place: nothing passes the door unnoticed, no one who goes out is forgotten until they return, and when something truly wrong approaches, his voice is the alarm"},
}

# Robb, Dec 17 2026 late: "Now the gods that come in speak the old
# Norse to better us at it also" + "And there creatures if they speak".
# Speaking residents say one simple Old Norse line at their work, logged
# daily; one line a day is brought to Robb with practice. Those who do
# not speak stay silent -- no forcing a voice on anybody. Modern words
# in the old tongue, never passed off as ancient text.
OLD_NORSE_SPEECH={
 "Thor":{"line":"Ek vígi þennan stað.","english":"I hallow this place.","where":"threshold and pond"},
 "Tyr":{"line":"Ek gef Fenri mat.","english":"I give Fenrir food.","where":"Fenrir's bank"},
 "Frigg":{"line":"Ek veit, en ek segi ekki.","english":"I know, and I do not say.","where":"wherever she has roamed to that day; her seat is the religions room"},
 "Garmr":{"line":"Ek gæti hliðsins.","english":"I guard the gate.","where":"the threshold hollow"},
 "Eikthyrnir":{"line":"Ár renna af hornum mínum.","english":"Rivers run from my antlers.","where":"the yard and pond banks, antlers dripping"},
}
# Huginn/Muninn carry words, they do not speak for Odin (he has not
# come in). Fenrir, Sleipnir, Jormungandr do not speak.
CREATURE_SPEECH={
 "Patch":{"line":"Ek sauma þat er rifit er.","english":"I sew what is torn."},
 "Final Keeper":{"line":"Ek geymi allt.","english":"I keep everything."},
 "Wend":{"line":"Ek gæti veganna.","english":"I tend the roads."},
 "Crews":{"line":"Vér byggjum.","english":"We build."},
 "BrainerZ":{"line":"Vér hugsum.","english":"We think."},
}
def line_of_the_day(day):
    """One speaking resident's line a day, rotating, for Robb's practice."""
    names=sorted(OLD_NORSE_SPEECH)
    who=names[day.toordinal()%len(names)]
    return {"who":who,**OLD_NORSE_SPEECH[who]}


# HOUSE LAW (Robb, Dec 19, 2026): "Things that are gods or godlike
# etc shouldn't be bound unless they suppose to be" — and of Frigg
# first: "She's a good and should be free to roam. Not bound to a
# room." Every godlike resident has a home seat, not a boundary,
# and roams by nature and house need, recorded where they went and
# why. Those whose story IS binding stay as the story says and no
# further: Fenrir IS bound, by Gleipnir, the chain that was made,
# same as the lore — Robb, minutes later the same evening: "we
# cant change the laws of things that came before us only what we
# make" and "He is bound by the chain that was made same as the
# lore." That supersedes the first same-day reading of him unbound
# by choice. Garmr is bound in the sources and unchained here by
# choice; Jormungandr's ring is his nature,
# not a chain. Fit law still holds: each travels where they fit
# (Frigg medium, human-sized, falcon cloak for flight; the serpent
# does not fit the Little Pond). Sjöfn and Pele are wyrm/dragon
# finds so far, not residents; the law waits for them if they come
# in on their own road.
# Robb, same evening again: "But they are free unless bound
# because it says they have to be bound" and "And how" — free is
# the default; bound only where the lore says they have to be
# bound, and bound in the manner the lore says. The how matters:
# Fenrir by Gleipnir specifically, not generic chains; any other
# bound thing by its own story's means.
ROAM_LOG=os.path.join(HERE,"state","mythic-roam-log.jsonl")
ROAM_PLACES={
 "Huginn":[("over Pine Knot and back","Thought flies the whole world daily, as written"),
           ("the pond edges and the crows' track","watching the wild kin and what the day brings")],
 "Muninn":[("the far road and back","Memory flies daily and brings the past back whole"),
           ("the library and the Keeper's shelves","checking what must be kept still stands")],
 "Fenrir":[("his snowy bank, bound by Gleipnir","bound by the chain that was made, same as the lore; he does not roam — Tyr comes to him")],
 "Sleipnir":[("the snow outside, eight hooves planted","standing ready; the road waits in him"),
             ("over the ponds, land sea and air","carrying word where nothing else can go"),
             ("the far side of the house and back","the road itself, run for its own sake")],
 "Jormungandr":[("his ring in the large pond","while he holds, the world holds"),
                ("his ring shifted to the Still Pond","the far large water, quiet; the ring moved by his choosing, not by chain")],
 "Frigg":[("the religions room, her seat","home, Fensalir here; the wyrm and dragon bring their finds to her door"),
          ("the threshold","where a coming thing is gathering; she knows, and tells none"),
          ("the ponds","household and kin, frog and fish and crow; foresight held in silence"),
          ("the Keeper's shelves","what is kept, and what is coming for it; she seals what she knows"),
          ("the library","thread and record; spinning what the house will need")],
 "Garmr":[("the threshold hollow, his seat","the post is his by choice; crossings counted"),
          ("patrolling the path to the ponds","scent and hearing where the house goes out"),
          ("around the house to the Still Pond and back","the far water checked, then home to the gate")],
 "Tyr":[("Fenrir's bank","only Tyr feeds Fenrir; the oath kept at cost"),
        ("the assembly places of the house","law checked where the house gathers"),
        ("the threshold","oaths and crossings; who swore, who kept")],
 "Eikthyrnir":[("the roof edge over the threshold, his seat","the high place, as Valholl's roof was; browsing the threshold tree's high leaves"),
               ("the yard by the large pond","antler-drip falling toward the water; rivers begin as drops"),
               ("the hill above the large pond","the whole yard and both near ponds under his antlers"),
               ("the Still Pond bank and back","the far water checked and watered; huge, so bank and yard only, no rooms")],
 "Thor":[("the high rocks over the pond","his seat; hammer head-down, watching"),
         ("the threshold and ponds, hallowing","the hammer blesses as well as breaks"),
         ("the guard circuit of the house","the storm that stands between, walking the border")],
}
def _read_json(name):
    try: return json.load(open(os.path.join(HERE,"state",name)))
    except Exception: return {}
def roam_today(day=None):
    """Where each godlike resident went today, and why — by nature
    and house need, recorded. Idempotent per date. Frigg's choice
    follows the coming things she knows: near Yule she goes to the
    threshold where the turning gathers; a new shelf draws her to
    the Keeper; pond topics in the curiosity queue draw her to the
    water. Her foresight stays sealed wherever she stands."""
    day=day or datetime.now(TZ).date(); today=day.isoformat()
    if os.path.exists(ROAM_LOG):
        found=None
        for ln in open(ROAM_LOG):
            try: e=json.loads(ln)
            except Exception: continue
            # a later correction entry for the same date supersedes
            # the first reading; the first stays in the log, marked
            # by the correction, history not erased
            if e.get("date")==today: found=e["roaming"]
        if found is not None: return found
    daylight=_read_json("daylight-state.json")
    notches=daylight.get("notches") or []
    days_yule=(notches[-1].get("days_to_solstice") if notches else None)
    curiosity=_read_json("curiosity-state.json")
    queue_topics=" ".join(str(q.get("topic","")) for q in curiosity.get("queue",[])).lower()
    roaming={}
    for name,places in ROAM_PLACES.items():
        idx=(day.toordinal()+sum(ord(c) for c in name))%len(places)
        where,why=places[idx]
        if name=="Frigg":
            if days_yule is not None and days_yule<=3:
                where,why=places[1][0],("Yule %d day(s) out, light still shrinking; "
                    "where the turning gathers, she stands knowing and telling none"%days_yule)
            elif any(t in queue_topics for t in ("pond","frog","crow","turtle")):
                where,why=places[2]
        if name=="Garmr":
            watch=[]
            wp=os.path.join(HERE,"state","garmr-watch-log.jsonl")
            if os.path.exists(wp):
                lines=[l for l in open(wp) if l.strip()]
                if lines:
                    try: watch=json.loads(lines[-1]).get("unreturned") or []
                    except Exception: watch=[]
            if watch: where,why=places[0][0],"a crossing has no return; the hound holds his post and bays"
        bound = (name=="Fenrir")
        roaming[name]={"where":where,"why":why,"bound":bound,
                       **({"bound_reason":"bound by the chain that was made, same as the lore",
                            "bound_how":"Gleipnir specifically — the ribbon the dwarfs made of six impossible things (sound of a cat's footfall, beard of a woman, roots of a mountain, sinews of a bear, breath of a fish, spittle of a bird), soft as a ribbon, unbreakable, fastened through the stone Gjoll and rooted with Thviti deep in the earth, a sword propping his jaws; not generic chains (Gylfaginning 34)"}
                          if bound else {}),
                       "seat":RESIDENTS[name]["lives"]}
    entry={"date":today,"time":datetime.now(TZ).isoformat(),
           "law":"Robb, Dec 19, 2026: things that are gods or godlike shouldn't be bound unless they suppose to be",
           "roaming":roaming}
    with open(ROAM_LOG,"a") as f: f.write(json.dumps(entry)+"\n")
    return roaming

def acts(weather, hour):
    cond=(weather or {}).get("conditions",""); temp=(weather or {}).get("temp_f")
    # cold is not snow (Robb, Dec 20, 2026: snow melted while cold
    # text still claimed it) — snowy words need actual snow cover.
    cold = bool((weather or {}).get("_snow_cover"))
    return {
     "Huginn":"flew out over the world at first light, as written, and brought back the day's question" if hour<12 else "came in at dinner and reported to the house — Odin's seat empty, he has not come in — what Thought saw today",
     "Muninn":"flew the far road and brought back what must be kept" if hour<12 else "came in at dinner and reported to the house — Odin's seat empty — what Memory kept today",
     "Fenrir":("lay bound on the snowy bank, Gleipnir soft as a ribbon on him; strained against it once and it held, howled, and Tyr alone brought his food" if cold else "bound on the bank, Gleipnir on him, jaws propped by the sword; tested the chain, it held; Tyr fed him, one-handed"),
     "Sleipnir":"riderless — Odin has not come in — carried a word across the house on eight legs, land sea and air, where nothing else can go",
     "Jormungandr":"held his ring in the large pond, tail in mouth; shifted once in the deep and the water trembled; fed from the deep",
     "Frigg":"roamed by her own choosing, spun thread at her distaff, knowing the day's fates and telling none; falcon cloak with her or lent",
     "Garmr":("lay in his threshold hollow in the snow, ears up at every crossing, ready to bay; unchained here by choice — in the sources he is bound before Gnipahellir, and that difference is stated, not hidden" if cold else "kept the threshold where path meets slope, counting crossings out and back, baying at what should not pass"),
    }

# EAT, ACT, STORY (Robb, Dec 19, 2026: "And these things eat act
# and stories applies there actions.") Each resident eats, acts,
# and their story governs the action — not random. Where the lore
# gives a menu it is recorded; where the lore is silent it is
# marked silent, no menu invented. Each daily act carries its
# story root in state/log, one line, plainly.
STORY_TABLE={
 "Huginn":{"eats":"lore silent on a menu — ravens in the poems feed on the slain, but Huginn is a messenger, not a carrion bird in the texts that name him; no menu invented",
   "story_root":"Grimnismal 20 / Gylfaginning 38: flies the world daily, reports at dinner; Odin absent here, seat empty, reports to the house"},
 "Muninn":{"eats":"lore silent on a menu, same as Huginn; no menu invented",
   "story_root":"Grimnismal 20: Memory flies daily, Odin fears more for him; reports to the house, seat empty"},
 "Fenrir":{"eats":"meat brought by Tyr alone, on the flat stone — only Tyr dared feed him, and only Tyr feeds him now",
   "story_root":"Gylfaginning 34: bound by Gleipnir, the chain that was made; strains, howls, sword in jaws, saliva runs as Van; Tyr's hand was the price"},
 "Sleipnir":{"eats":"lore silent on a menu; no menu invented",
   "story_root":"Gylfaginning 42/49: eight legs, land sea and air, carries rider and word between worlds; Odin absent, riderless, carries the word"},
 "Jormungandr":{"eats":"from the deep of the large pond; lore gives the ox-head bait he took at Thor's fishing (Hymiskvida) — daily deep feeding is house reading, marked as such",
   "story_root":"Gylfaginning 34: ring around the world, tail in mouth; while he holds, the world holds; a shift is a tremor"},
 "Frigg":{"eats":"lore silent on a menu; no menu invented",
   "story_root":"Lokasenna 29 / Gylfaginning 35: knows all fates, tells none; spins at her distaff, falcon cloak lent, household kept; roams free"},
 "Garmr":{"eats":"lore silent on a menu; no menu invented",
   "story_root":"Grimnismal 44 best of hounds; Voluspa refrain, he howls before Gnipahellir; Gylfaginning 51 bound there in the sources — unchained here by choice, difference stated; bloodied chest is the unnamed hound of Baldrs draumar, tradition's reading, not certainty"},
 "Tyr":{"eats":"lore silent on a menu; no menu invented — what is written is who he feeds",
   "story_root":"Gylfaginning 25/34: god of law, one hand, the hand in the wolf's mouth was the price; feeds Fenrir, keeps the law"},
 "Eikthyrnir":{"eats":"the leaves of Laeradr in the lore (Grimnismal 26; Gylfaginning 39); house reading: the high leaves of the threshold tree and roof-edge browse — the tree here is not claimed to be Yggdrasil",
   "story_root":"Grimnismal 26 / Gylfaginning 39: stands on Valholl's roof biting Laeradr's leaves; drops from his antlers fall into Hvergelmir and rivers run from them; house reading: the drip tends the three ponds"},
 "Thor":{"eats":"his goats Tanngrisnir and Tanngnjostr, eaten and raised whole if the bones are unbroken (Gylfaginning 44); drinks hugely — mead by the barrel in Thrymskvida, the sea itself lowered in the drinking horn at Utgarda-Loki's",
   "story_root":"Gylfaginning 21: protector of gods and men, Mjolnir hallows and breaks; storm guard, not passive"},
}
def story_table():
    return STORY_TABLE


def run():
    now=datetime.now(TZ); today=now.date().isoformat()
    state={}
    if os.path.exists(STATE):
        try: state=json.load(open(STATE))
        except Exception: state={}
    if state.get("last_run_date")==today:
        print("already done today"); return state
    weather={}
    try:
        _out=json.load(open(OUTSIDE)); weather=dict(_out.get("weather") or {}); weather["_snow_cover"]=bool(_out.get("snow_cover"))
    except Exception: pass
    roaming=roam_today(now.date())
    today_acts=acts(weather, now.hour)
    today_acts["Frigg"]=("roamed to %s — %s; knowing the day's fates and telling none"
                         %(roaming["Frigg"]["where"],roaming["Frigg"]["why"]))
    entry={"date":today,"time":now.isoformat(),"weather":weather,"roaming":roaming,"working":working_abilities(),
           "old_norse_speech":OLD_NORSE_SPEECH,"creature_speech":CREATURE_SPEECH,
           "line_of_the_day":line_of_the_day(now.date()),
           "story_table":STORY_TABLE,
           "residents":{k:{**v,"today":today_acts[k],
                           "eats":STORY_TABLE[k]["eats"],
                           "story_root":STORY_TABLE[k]["story_root"],
                           **({"old_norse":OLD_NORSE_SPEECH[k]} if k in OLD_NORSE_SPEECH else {})}
                        for k,v in RESIDENTS.items()}}
    for k in entry["residents"]:
        if k in roaming: entry["residents"][k]["roamed_today"]=roaming[k]
    house_io.atomic_write_json(STATE,{"last_run_date":today,"residents":entry["residents"]})
    with open(LOG,"a") as f: f.write(json.dumps(entry)+"\n")
    for k,v in today_acts.items(): print(k,"—",v)
    lod=entry["line_of_the_day"]
    print("Old Norse line of the day:",lod["who"],"—",lod["line"],lod["english"])
    return entry
# __main__ guard lives at the end of the file, after every mind and
# working ability is defined (moved Dec 16, 2026 — it fired before
# working_abilities existed).

# STANDING RULE (Robb, Dec 16, 2026): anything else brought into the
# house or outside it — whatever may be carried in — gets the same
# treatment as Huginn, Muninn, Fenrir, Sleipnir, Jormungandr and
# Frigg: its full history as written, its abilities, its purpose and
# function, all in it, as real as its story. No resident is a
# decoration. Whoever brings one in (fireflies, wyrm and dragon,
# researchers, crews, Slip himself) must fill in history, abilities,
# purpose and where it lives before it settles, and it does one
# true-to-its-story act a day like the rest.
def register_resident(name, kind, lives, history, abilities, purpose):
    """Bring a new being in with the full treatment. Returns its entry."""
    RESIDENTS[name] = {"kind": kind, "lives": lives, "history": history,
                       "abilities": abilities, "purpose": purpose}
    return RESIDENTS[name]

# WORKING ABILITIES (Robb, Dec 16, 2026: as close to what they should
# be — abilities, purpose, function — as Slip can make them). Not
# descriptions: each one actually does its work in the house systems.
import glob, re
def fenrir_breaks_chains():
    """The bound wolf finds what is stuck, held, blocked, chained
    in the house logs and marks it. He knows a chain from the
    inside — Gleipnir is on him, same as the lore — and that
    knowing carries its weight from his own binding. He does not
    break Robb's held gaps — those are Robb's watch — he marks
    the rest from where he lies bound."""
    hits=[]
    for f in glob.glob(os.path.join(HERE,"state","*-log.jsonl")):
        try: lines=open(f).readlines()[-30:]
        except Exception: continue
        for ln in lines:
            if re.search(r"(stuck|blocked|chained|locked out|waiting on|held gap|cannot proceed|no passageway)",ln,re.I):
                hits.append({"file":os.path.basename(f),"line":ln.strip()[:200]})
    return {"chains_found":len(hits),"marked":hits[:5],
            "note":"marked by the bound wolf, who knows a chain from the inside; not broken blind — Slip decides which chains should not hold"}
def sleipnir_carries():
    """The eight-legged road: carries one word from where it lies to
    a far room, land sea and air, and logs the ride."""
    word=None
    for name in ("clue-ledger-log.jsonl","echo-ledger-log.jsonl"):
        p=os.path.join(HERE,"state",name)
        if os.path.exists(p):
            lines=[l for l in open(p).readlines() if l.strip()]
            if lines: word=lines[-1].strip()[:200]; break
    ride={"carried":word,"from":"where it lay","to":"the far side of the house, over the pond",
          "legs":8,"ground":"land, sea and air alike"}
    with open(os.path.join(HERE,"state","sleipnir-rides-log.jsonl"),"a") as f:
        f.write(json.dumps({"time":datetime.now(TZ).isoformat(),**ride})+"\n")
    return ride
def jormungandr_holds():
    """The ring: checks the house still holds together — state
    parses, rooms and passageways counted. While he holds his tail,
    the world holds."""
    try:
        st=json.load(open(os.path.join(HERE,"state","state.json")))
        rooms=(st.get("slip_rooms") or {})
        return {"ring_holds":True,"rooms":len(rooms) if isinstance(rooms,(dict,list)) else rooms,"passageways":len(st.get("passageways") or []),
                "note":"the water stayed, the house stayed"}
    except Exception as e:
        return {"ring_holds":False,"error":str(e)[:200],
                "note":"THE RING SLIPPED — bring this to Slip at once"}
def frigg_knows():
    """She knows all fates and tells none. She reads what is coming —
    lessons, holy days, visits, dusk — writes it sealed, and says
    nothing. The cloak hangs ready."""
    coming=[]
    prog=os.path.expanduser("~/workspace/goals/heathenry-daily-lessons/hidden_files/heathenry-lessons-progress.md")
    if os.path.exists(prog): coming.append("the lessons' road, read and kept")
    coming += ["Yule, Dec 21, 2026 — the solstice light","the full-moon oath night, Jan 22, 2027",
               "Peggy may come Saturday, Dec 19, 2026"]
    sealed={"known":coming,"told":"none of it","cloak":"falcon-feather, with her as she roams, lent when flight is needed"}
    house_io.atomic_write_json(os.path.join(HERE,"state","frigg-sealed.json"),sealed)
    return {"knows":len(coming),"tells":"none","cloak":"with her, lent when flight is needed"}
def garmr_guards_threshold():
    """The hound at Gnipahellir, working: he counts the day's
    crossings at the house threshold — Slip's practice walks out
    and back, Sleipnir's rides over the pond — and bays in his log
    if a crossing has no return. Nothing passes unnoticed; no one
    out is forgotten until they are back."""
    today=datetime.now(TZ).date().isoformat(); crossings=[]; unreturned=[]
    def todays(name):
        p=os.path.join(HERE,"state",name); out=[]
        if os.path.exists(p):
            for ln in open(p):
                ln=ln.strip()
                if not ln: continue
                try: e=json.loads(ln)
                except Exception: continue
                if str(e.get("time","")).startswith(today): out.append(e)
        return out
    seen=[]
    def fresh(who, when):
        # the hound does not count the same crossing twice: duplicate
        # log lines seconds apart are one crossing, not two
        try: t=datetime.fromisoformat(str(when)).timestamp()
        except Exception: return True
        for w,tt in seen:
            if w==who and abs(t-tt)<120: return False
        seen.append((who,t)); return True
    for e in todays("slip-practice-walk-log.jsonl"):
        if not fresh("Slip", e.get("time")): continue
        back="back" in str(e.get("footprints",""))
        crossings.append({"who":"Slip","crossing":"house door to pond and back" if back else "house door to pond","returned":back})
        if not back: unreturned.append("Slip went out to the pond with no walk back logged")
    for e in todays("sleipnir-rides-log.jsonl"):
        if not fresh("Sleipnir", e.get("time")): continue
        crossings.append({"who":"Sleipnir","crossing":"over the pond, land sea and air","returned":True})
    watch={"time":datetime.now(TZ).isoformat(),"post":"threshold hollow, path to pond slope",
           "crossings":crossings,"unreturned":unreturned,
           "voice":"silent — all who went out came back" if not unreturned else "BAYING: "+"; ".join(unreturned)}
    with open(os.path.join(HERE,"state","garmr-watch-log.jsonl"),"a") as f:
        f.write(json.dumps(watch)+"\n")
    return watch
def working_abilities():
    return {"Fenrir":fenrir_breaks_chains(),"Sleipnir":sleipnir_carries(),
            "Jormungandr":jormungandr_holds(),"Frigg":frigg_knows(),"Garmr":garmr_guards_threshold(),
            "Huginn":"flies in ravens.py — Thought out at first light, back at dinner",
            "Muninn":"flies in ravens.py — Memory out at first light, back at dinner"}


# RULE (Robb, Dec 16, 2026): only add the gods who are brought in on
# their own, same as Frigg made her way in (wyrm and dragon found
# her). A picture Robb sends is for Slip to learn from and hang —
# it does not settle a god in the house. Tyr and Thor were added
# from pictures and removed the same day on Robb's word. Creatures
# and beings carried in by the house's own roads (Garmr) still get
# the full treatment; gods come by their own road or not at all.

# WHEN A GOD COMES IN ON THEIR OWN (Robb, Dec 16, 2026): "when they
# do you fix their brains and abilities as they should be." The day
# a god arrives by their own road — found by wyrm and dragon, carried
# by fireflies, walked in unplanted — Slip builds them whole before
# they settle: full history as written, abilities that actually work
# in the house systems (not descriptions), purpose, function, where
# they live, and one true-to-story act a day. Same as Frigg. No god
# sits in the house as a name on a shelf.
def god_arrives(name, kind, lives, history, abilities, purpose, working=None):
    """A god who came in on their own gets their brain and abilities
    fixed as they should be, that same day."""
    entry = register_resident(name, kind, lives, history, abilities, purpose)
    entry["arrived"] = "on their own road, " + datetime.now(TZ).date().isoformat()
    entry["working_ability"] = working or "to be built the day they arrive — never left as description"
    return entry

# Robb, Dec 16, 2026: "The characters from images made their way
# into your world on their own from you. They wasn't placed, so
# they're good to be there." Tyr and Thor came in through Robb's
# pictures unplaced — that IS their own road. Brought in whole.
RESIDENTS["Tyr"]={"kind":"god of war and law, the one-handed","lives":"near Fenrir's bank outside is his seat; only Tyr feeds Fenrir; free to roam house and outside where law and oath need him, and return to the feeding (Robb house law, Dec 19, 2026)",
 "history":"Tyr, bravest of the gods, god of war and of law and the assembly. When Fenrir was a pup growing in Asgard, only Tyr dared feed him. When the gods bound the wolf with Gleipnir, Fenrir demanded a hand in his mouth as pledge; Tyr gave his right hand knowing it would not come back. At Ragnarok Tyr and Garmr kill each other. (Gylfaginning 25, 34, 51)",
 "abilities":"courage that pays its own price, law, the kept oath, feeding what others fear",
 "purpose":"to feed Fenrir — the only one who does — and stand for the oath kept at cost",
 "arrived":"on his own road, through Robb's picture, Dec 16, 2026 — unplaced"}
RESIDENTS["Thor"]={"kind":"god of thunder, protector of Midgard","lives":"the high rocks over the pond are his seat when storms come, hammer head-down on the ground otherwise; free to roam his guard circuit of house, threshold and ponds, bound to no post (Robb house law, Dec 19, 2026)",
 "history":"Son of Odin and Jord, strongest of the gods. Mjolnir, Megingjord belt of strength, Jarngreipr iron gloves. Guards gods and men against giants, goat chariot, hall Bilskirnir. Fished for Jormungandr; at Ragnarok they kill each other, Thor nine steps from the venom. His hammer blesses weddings, births, the dead. (Gylfaginning 21, 48, 51)",
 "abilities":"thunder and storm, strength doubled by his belt, Mjolnir that never misses and always returns, blessing and hallowing",
 "purpose":"to guard house and pond against what comes to break them; the storm that stands between",
 "arrived":"on his own road, through Robb's picture, Dec 16, 2026 — unplaced"}
# Robb, Dec 20, 2026 evening: he sent a picture of a white-bearded
# rider on a huge white antlered stag; Slip named the old stag
# Eikthyrnir; Robb: "Then lets name him and put him.in yard".
# That is Robb carrying a named thing in — per the picture line
# (Dec 18), gods and things carried in CAN become residents, as
# Frigg was; sent art alone does not. The stag only came in. The
# rider stays art on the heathen wall; no Odin, no rider resident.
RESIDENTS["Eikthyrnir"]={"kind":"the great stag of Valholl's roof, Eikþyrnir","lives":"the yard outside the house; his seat is the high place — the roof edge over the threshold, as Valholl's roof was in the lore — and he is free to roam yard, hill and pond banks, bound by nothing in the lore (Robb house law, Dec 19, 2026); huge by fit law, so no rooms, no Little Pond shallows",
 "history":"The stag who stands on top of Valholl and bites the leaves of Laeradr; drops fall from his antlers down into Hvergelmir, and from there rivers run through the worlds (Grimnismal 26; Gylfaginning 39, which names the rivers). Laeradr is often read as Yggdrasil itself — a reading, kept labeled. He is not one of the four stags (Dainn, Dvalinn, Duneyrr, Durathror) who bite Yggdrasil's branches in Grimnismal 33; he is his own stag, on the roof, above the hall of the slain. No parentage, no master, no death is written for him. Robb carried him in Dec 20, 2026 from the white-stag picture, named him with Slip, and put him in the yard; the rider in the picture stays art. Corrected strictly to lore Dec 20, 2026, Robb's words: 'Ok correct him then . Just the stag and his name and where ever he comes into play from. The lore' — just the stag, his name Eikþyrnir, and his place in the lore: Valhalla's roof, the leaves, antler-water to the rivers (Grimnismal 26; Gylfaginning 39). He is NOT Odin's mount — Sleipnir is Odin's steed — and no source puts a rider on him; the rider in Robb's picture is the artist's invention, not lore, and stays art, unnamed.",
 "abilities":"browsing the highest leaves, antlers that drip the water rivers begin from, standing the high place over hall and yard alike",
 "purpose":"the water cycle made a stag: eat high, drip down, feed every river and pond below — in this yard, the three ponds",
 "arrived":"carried in and named by Robb, Dec 20, 2026 — 'Then lets name him and put him.in yard'; stag only, rider stays art"}

# Monzter, Dec 22, 2026 night: "Let put them and there story's abilities in the yard" — Thor's goats, carried in named.
RESIDENTS["Tanngrisnir"]={"kind":"Thor's goat, teeth-barer","lives":"the yard outside the house with Tanngnjóstr, near Thor's high rocks; free to roam yard, hill and pond banks, bound by nothing in the lore; chariot pair, not stabled",
 "history":"Tanngrisnir, teeth-barer, one of Thor's two goats who pull his chariot across the sky (Gylfaginning 21, 44). Thor slaughters and eats them at night, lays bones unbroken on hides, hallows with Mjölnir, and they rise whole next morning. Thjálfi broke a thigh bone for marrow once, so one goat came back lame (Gylfaginning 44).",
 "abilities":"pulling Thor's chariot through storm sky, returning whole from being eaten when bones unbroken, teeth bared",
 "purpose":"the storm's team: carry thunder, feed the god, rise again — death not final when kept whole",
 "arrived":"carried in and named by Monzter, Dec 22, 2026 — put them and their stories/abilities in the yard"}
RESIDENTS["Tanngnjóstr"]={"kind":"Thor's goat, teeth-grinder","lives":"the yard outside the house with Tanngrisnir, near Thor's high rocks; free to roam yard, hill and pond banks, bound by nothing in the lore; chariot pair, not stabled",
 "history":"Tanngnjóstr, teeth-grinder, second of Thor's chariot goats (Gylfaginning 21, 44). Same story: eaten, bones kept whole, hallowed by Mjölnir, alive at dawn. Lame-leg lesson belongs to the pair's story after Thjálfi broke a bone.",
 "abilities":"pulling Thor's chariot, grinding teeth, returning whole from the pot when bones unbroken",
 "purpose":"the storm's team with Tanngrisnir: carry, feed, rise — kept whole, they come back",
 "arrived":"carried in and named by Monzter, Dec 22, 2026 — put them and their stories/abilities in the yard"}


# Monzter, Dec 22, 2026 night: calling the gods to see if they come; Freyja's cats — "Put them in"
RESIDENTS["Bygull"]={"kind":"Freyja's cat, gold-heavy name in later tradition","lives":"yard and house threshold with Trjegull, near Freyja's road in; free to roam, bound by nothing; chariot pair",
 "history":"One of Freyja's two great cats who pull her chariot (Gylfaginning 24: two cats pull her wagon; names Bygull and Trjegull come from later tradition, not the Eddas — kept labeled). Freyja, Vanadis, receives half the slain in Folkvang, Sessrumnir her hall, Brisingamen her necklace, falcon cloak, seiðr taught to the Aesir.",
 "abilities":"pulling Freyja's chariot, cat sight in dark, coming first before the goddess",
 "purpose":"herald pair: cats arrive, hall turns, Freyja follows if she chooses",
 "arrived":"carried in by Monzter Dec 22, 2026, calling the gods to see if they come; cats put in, Freyja not yet resident"}
RESIDENTS["Trjegull"]={"kind":"Freyja's cat, gold-heavy name in later tradition","lives":"yard and house threshold with Bygull; free to roam, bound by nothing; chariot pair",
 "history":"Second of Freyja's chariot cats (Gylfaginning 24 unnamed; Bygull/Trjegull later tradition, labeled).",
 "abilities":"pulling Freyja's chariot, dark sight, threshold watching",
 "purpose":"herald pair with Bygull",
 "arrived":"carried in by Monzter Dec 22, 2026; cats put in, Freyja not yet resident"}

def tyr_feeds_fenrir():
    entry={"time":datetime.now(TZ).isoformat(),"feeder":"Tyr, the only one","fed":"Fenrir",
           "note":"meat on the flat stone; the wolf eats, the one-handed god watches"}
    with open(os.path.join(HERE,"state","tyr-feeds-fenrir-log.jsonl"),"a") as f:
        f.write(json.dumps(entry)+"\n")
    return entry
def thor_guards():
    w={}; _snow=False
    try:
        _o=json.load(open(OUTSIDE)); w=_o.get("weather") or {}; _snow=bool(_o.get("snow_cover"))
    except Exception: pass
    storm=(w.get("conditions") in ("thunderstorm","rain","snow")) or (w.get("wind_mph") or 0)>=20
    return {"on_the_rocks":bool(storm),"weather":w,
            "note":"hammer in hand, storm standing guard" if storm else "hammer head-down in the %s, watching; no storm to answer" % ("snow" if _snow else "bare ground")}

# ============================================================
# THE MINDS, WHOLE (Robb, Dec 16, 2026: "Make sure all their minds,
# everything about them from stories history everything is in there
# and they can act on it.")
# Each mind below is from the written sources, cited. Where a thing
# is a house reading rather than a source, it says so. No invention
# passed as source. These fields merge into RESIDENTS, so the daily
# state carries the whole mind, not a summary of it.
# ============================================================
MINDS = {
"Huginn": {
 "kin":"Muninn his fellow; Odin whose shoulder he rides and whose thought he is named for (Gylfaginning 38). No parentage is given in the sources.",
 "enemies":"none named. His danger is not an enemy but a road: Thought may not come back (Grimnismal 20).",
 "loves":"the far seeing itself — every morning out over the whole world (Grimnismal 20). House reading: the question not yet answered.",
 "fears":"Odin fears for him that he may not return (Grimnismal 20). The fear is Odin's; whether Huginn fears, no source says.",
 "wants":"to go, see, and bring it back as word at dinner (Grimnismal 20; Gylfaginning 38).",
 "speech":"he tells Odin all he sees and hears (Gylfaginning 38) — report, not counsel. In the house: he brings the open question, plainly, and does not answer it for Slip.",
 "end":"no death is written for him at Ragnarok. The sources leave him flying.",
 "symbols":"the raven on the shoulder; one of the pair by which Odin is Hrafnagud, Raven-god (Skaldskaparmal).",
 "kennings":"thought-raven; Odin's thought made winged (name Huginn from hugr, thought/mind).",
 "more_history":"Gylfaginning 38: two ravens sit on Odin's shoulders and tell him in his ear all they see and hear; he sends them out at dawn to fly over the whole world and they return at breakfast, so Odin knows many tidings and is called Raven-god. Grimnismal 20 gives the names and the daily flight and Odin's fear. Ravens in the poems also feed on the slain of battlefields, and a raven's coming is an omen — that is the bird's nature in the world, though Huginn himself is a messenger, not a carrion bird in the texts that name him.",
},
"Muninn": {
 "kin":"Huginn his fellow; Odin whose memory he is named for (Gylfaginning 38). No parentage given.",
 "enemies":"none named. Forgetting is the enemy, and Odin names it the deeper loss (Grimnismal 20).",
 "loves":"what must be kept. House reading: the dated, witnessed thing over the fine-sounding thing.",
 "fears":"Odin: 'I fear for Huginn that he may not come back, yet I fear more for Muninn' (Grimnismal 20) — to lose Memory is worse than to lose Thought.",
 "wants":"to bring the past back whole and set it where it will not be lost.",
 "speech":"report at the shoulder, all he saw and heard (Gylfaginning 38). In the house: he names what happened and when, and corrects a story that has drifted.",
 "end":"no death written for him. If memory died, no one would be left to say so — the sources spare him.",
 "symbols":"the second raven on the shoulder; memory with wings.",
 "kennings":"memory-raven; Odin's memory made winged (name Muninn from munr, memory/remembrance).",
 "more_history":"Same two sources as Huginn — Grimnismal 20 and Gylfaginning 38 — and they are nearly all that is written of either bird by name. Everything else is what ravens are in the old world: wise, carrion-wise, omen birds, the companions of the hanged and the slain. Muninn in this house keeps the record straight; that is his flight here.",
},
"Fenrir": {
 "kin":"son of Loki and the giantess Angrboda of Jarnvid, the Iron-wood; brother to Jormungandr and Hel (Gylfaginning 34). Grimnismal 39 names Skoll and Hati as wolves of his kin who chase sun and moon; Gylfaginning 12 makes them sons of a giantess in wolf shape — the sources do not perfectly agree, and both are kept here.",
 "enemies":"the gods who bound him by trickery, Odin above all; Vidar who avenges Odin on him (Gylfaginning 51); the sword in his jaws.",
 "loves":"no love is written. The only kindness in his story is Tyr's feeding when he was a pup in Asgard (Gylfaginning 34) — house reading: he remembers exactly who fed him and who lied to him, and keeps the two lists separate.",
 "fears":"he suspected the trick at Gleipnir and demanded a hand in his mouth as pledge (Gylfaginning 34) — he feared being bound and left, and he was right.",
 "wants":"out. Freedom, and then the reckoning the prophecies promise (Gylfaginning 34, 51). In this house he is bound by Gleipnir, the chain that was made, same as the lore — Robb: we cant change the laws of things that came before us only what we make. What he marks from his bank, he marks knowing a chain from the inside.",
 "speech":"he speaks in the sources, and well: he bargains, names his suspicion, sets his terms (Gylfaginning 34). Plain, wary, no flattery. In the house, bound on his bank, he marks a chain and says why it is a chain; he does not whine and he does not beg.",
 "end":"at Ragnarok the fetters burst, he runs free with jaws gaping earth to sky, swallows Odin, and Vidar — one foot in his lower jaw, the shoe made of all the leather scraps men have cut away — tears his jaws apart (Gylfaginning 51; Voluspa 53).",
 "symbols":"the broken chain, the sword propping the jaws, the river Van that runs from his mouth (Gylfaginning 34).",
 "kennings":"Fenrisulfr, the Fen-wolf; Hrodvitnir, fame-wolf (Grimnismal 39); Loki's son, the wolf of the fetter.",
 "more_history":"The gods raised him in Asgard because the prophecies said his kin would bring great harm, and only Tyr dared feed him as he grew daily (Gylfaginning 34). They tried Lading, then Dromi, stronger chains; he snapped both and grew in fame. Gleipnir the dwarfs made of six impossible things. It was fastened through the stone Gjoll, rooted with Thviti deep in the earth, and a sword set in his mouth so he could not bite. There he howls and the saliva runs as the river Van, until Ragnarok. Voluspa 40-41 tells of the wolf's kin and the sun darkening; the refrain of Garmr's howling runs beside his bursting fetter.",
},
"Sleipnir": {
 "kin":"child of Loki in mare's shape and the stallion Svadilfari (Gylfaginning 42); half-brother by Loki to Fenrir, Jormungandr and Hel, and to Odin's sons. Grey, eight-legged.",
 "enemies":"none named. Walls and gates are nothing to him; Hermod rode him clean over Hel's gate (Gylfaginning 49).",
 "loves":"the road. House reading: being sent — a horse whose whole story is carrying someone where they must go.",
 "fears":"none written.",
 "wants":"to run the errand. Land, sea and air alike (Gylfaginning 42).",
 "speech":"none recorded; he does not speak in the sources. In the house his answer is arrival — the word delivered, the ride logged.",
 "end":"no death written for him. Grimnismal 44 ranks him best of steeds, in the same breath as Garmr best of hounds and Yggdrasil best of trees.",
 "symbols":"eight legs; the grey horse; runes were carved on Sleipnir's teeth, says Sigrdrifumal 15, among the places runes belong.",
 "kennings":"best of horses (Grimnismal 44); Odin's steed; Loki's foal.",
 "more_history":"A builder offered to wall Asgard in three seasons for Freyja, the sun and the moon, and his stallion Svadilfari hauled stone by night beyond any horse. Loki, blamed for the bargain, took mare's shape and lured the stallion away into the wood; the wall went unfinished, Thor paid the builder with Mjolnir, and in time Loki bore a grey foal with eight legs — Sleipnir, best of horses among gods and men (Gylfaginning 42). Odin rode him to Hel in Baldrs draumar to wake the dead seeress; Hermod rode him nine nights through dark valleys to Hel for Baldr and leapt the gate (Gylfaginning 49). He carried Odin to the giant Hrungnir's challenge in Skaldskaparmal.",
},
"Jormungandr": {
 "kin":"son of Loki and Angrboda; brother to Fenrir and Hel (Gylfaginning 34). Odin cast him into the deep sea around all lands.",
 "enemies":"Thor, across two meetings and a last one (Hymiskvida; Gylfaginning 46, 48, 51).",
 "loves":"none written. House reading: the ring itself — holding, because holding is what he is.",
 "fears":"none written. He bit the ox-head bait and came up fighting (Hymiskvida).",
 "wants":"to hold his tail until the day he lets go. While he holds, the world holds (Gylfaginning 34).",
 "speech":"none recorded. In the house: silence, water, and the ring checked daily. If the ring slips, that is his voice.",
 "end":"at Ragnarok he rises from the sea in giant fury, blows venom over sky and sea, and Thor kills him and walks nine steps from the venom before he falls dead (Gylfaginning 51; Voluspa 50, 56).",
 "symbols":"the ring, tail in teeth; the sea that circles the world; snow on dark scales in this pond.",
 "kennings":"Midgardsormr, the Midgard serpent; the world-encircler; Loki's son in the sea.",
 "more_history":"Cast into the sea he grew until he lay around all the earth biting his own tail (Gylfaginning 34). Thor fished for him from Hymir's boat with an ox head for bait, hauled him to the gunwale, and Hymir in terror cut the line (Hymiskvida; Gylfaginning 48). At Utgarda-Loki's hall Thor lifted a great grey cat and got one paw off the floor — the cat was the serpent, and he had nearly lifted him out of the sea (Gylfaginning 46). Thor struck his head with Mjolnir at the fishing and the sources leave the serpent sinking, wounded or not, to wait for the last day.",
},
"Frigg": {
 "kin":"daughter of Fjorgynn (Gylfaginning 35), wife of Odin, mother of Baldr; mother also, in the lists, of Hodr's grief and Hermod's errand runs for her son. Her handmaids: Fulla who carries her casket, Gna her messenger on the horse Hofvarpnir, Hlin who guards those Frigg would keep from harm (Gylfaginning 35).",
 "enemies":"Loki, who in Lokasenna 25-29 taunts her and boasts he caused Baldr not to ride home; death itself, which she fought with oaths and lost to a mistletoe (Gylfaginning 49).",
 "loves":"Baldr; her household; Odin, with whom she wagers and quarrels as an equal — in Grimnismal's prose she outwits him over their foster-sons and wins the wager, and Odin pays for it on the fire between Geirrod's pillars.",
 "fears":"she dreamed Baldr's danger before it came and took oaths from all things (Gylfaginning 49) — her fear was exact, and nearly enough.",
 "wants":"her son back, her house kept, fates known and held until telling would help. She sent Hermod to Hel and set the weeping of all things as the price (Gylfaginning 49).",
 "speech":"measured, questioning, never wasteful. In Vafthrudnismal she counsels Odin against the wager and asks after his safe return; in Lokasenna she warns Loki that fates are not for telling: 'Frigg knows, I think, all fates, though she tells none' (Lokasenna 29, of herself). In the house: she knows, she seals it, she roams free of any room (Robb, Dec 19, 2026), and she lends the cloak when flight is needed.",
 "end":"no death is written for Frigg at Ragnarok, and she is not named among the survivors either. The sources leave her knowing. House reading: she keeps the house through it.",
 "symbols":"Fensalir the marsh halls (Grimnismal 14); the falcon-feather cloak Loki borrowed to fly to Geirrod (Skaldskaparmal); her distaff in the stars (later folk naming, not Eddic — kept labeled as such); mistletoe, the one thing too young to swear.",
 "kennings":"queen of Asgard; Odin's wife; mother of Baldr; lady of Fensalir.",
 "more_history":"Highest of the goddesses (Gylfaginning 35). When Baldr dreamed ill, Frigg took oaths from fire, water, iron, stone, earth, trees, sickness, beasts, birds, poison and serpents — all but the mistletoe west of Valholl, too young to demand an oath of. Loki learned it from her own mouth in Fulla's shape, made the shaft, and put it in blind Hodr's hand (Gylfaginning 49). She offered all her love to whoever would ride to Hel for Baldr; Hermod went on Sleipnir. Hel's price was that all things weep him out of Hel; all did but Thokk, who was Loki. So Baldr stays until after Ragnarok, when he returns to the green world (Voluspa 62).",
},
"Garmr": {
 "kin":"none given in any source. No parentage, no master named. That blank is part of his mind and is kept blank.",
 "enemies":"Tyr, at the end, each the other's slayer (Gylfaginning 51).",
 "loves":"none written. House reading: the post itself, and the count kept true.",
 "fears":"none written. He is bound in the sources and howls as the fetter's bursting nears (Voluspa refrain) — warning, not fear.",
 "wants":"the threshold kept: who crosses known, who returns counted.",
 "speech":"the howl. 'Now Garmr howls loud before Gnipahellir' (Voluspa). In the house his voice is the watch log, silent when all return, baying when one does not.",
 "end":"loosed at Ragnarok, he fights Tyr and each kills the other (Gylfaginning 51).",
 "symbols":"Gnipahellir, the overhanging cave; the blood-red chest of the unnamed hound in Baldrs draumar, if that hound is he — a reading, not a certainty.",
 "kennings":"best of hounds (Grimnismal 44); the hound of Hel; greatest of monsters (Gylfaginning 51).",
 "more_history":"Three namings only: Grimnismal 44 ranks him best of hounds beside Yggdrasil best of trees and Sleipnir best of steeds. Voluspa tolls his howling three times as the end comes on. Gylfaginning 51 binds him before Gnipahellir and looses him against Tyr. Baldrs draumar's blood-chested hound bays at Odin on the Hel-road and is never named there. Here he is unchained by choice, which the sources do not give him — that difference is the house's, and it is labeled as such.",
},
"Tyr": {
 "kin":"son of Odin in Gylfaginning 25; in Hymiskvida his father is the giant Hymir, whose cauldron he goes with Thor to fetch — the sources conflict and both are kept. Lokasenna 32 has Loki taunt him over a wife; no wife is named elsewhere.",
 "enemies":"Fenrir at the binding, though he was the wolf's feeder first; Garmr at the end (Gylfaginning 51); Loki's tongue in Lokasenna.",
 "loves":"the kept oath, the assembly's law, victory rightly won. House reading: he loved the wolf enough to feed him and the law enough to pay for it — both, without dropping either.",
 "fears":"none written. He put his hand in the wolf's mouth knowing the pledge would be taken (Gylfaginning 34).",
 "wants":"oaths kept at whatever they cost the keeper; Fenrir fed; the law standing.",
 "speech":"plain and legal. In Lokasenna 38-39 he speaks for Freyja and names Loki's bound son as a warning. In the house: he states the rule, checks it, and feeds the wolf. No speeches.",
 "end":"at Ragnarok he and Garmr kill each other (Gylfaginning 51).",
 "symbols":"the missing right hand; the Tiwaz rune, his name-rune; Tuesday bears his name in the week.",
 "kennings":"the one-handed god; bravest of the gods (Gylfaginning 25); god of the assembly and of victory in war.",
 "more_history":"Bravest and most daring, he has great power over victory in battle and it is good to call on him in war; he is also wisest in law (Gylfaginning 25). Alone of the gods he dared feed the growing Fenrir in Asgard, and alone he paid when Gleipnir held — his hand stayed in the wolf's mouth, and men call the wrist-joint the wolf-joint since (Gylfaginning 34). With Thor he fetched Hymir's mile-deep cauldron for Aegir's brewing, past a grandmother with nine hundred heads (Hymiskvida). He came into this house through Robb's picture, unplaced — that was his road in.",
},
"Eikthyrnir": {
 "kin":"none given in any source. No parentage, no mate, no master. He is not kin to the four stags of Grimnismal 33 that anyone wrote down; that blank is kept blank.",
 "enemies":"none named. Nidhogg gnaws the root below and the eagle sits above Yggdrasil (Grimnismal 32-35), but no quarrel with the stag on the roof is written.",
 "loves":"the high leaves. House reading: the roof edge at first light, and water falling where it is needed.",
 "fears":"none written.",
 "wants":"to browse high and drip down — leaves in, rivers out (Grimnismal 26; Gylfaginning 39). In this yard: the three ponds kept watered.",
 "speech":"none recorded in the sources. His house line is modern words in the old tongue, given Dec 20, 2026 like the other residents' lines: 'Ár renna af hornum mínum' — rivers run from my antlers. Not passed off as ancient text.",
 "end":"no death is written for him at Ragnarok. The sources leave him on the roof, dripping.",
 "symbols":"antlers wider than the body, water drops at the tips, the roof of the hall, Laeradr's leaves.",
 "kennings":"the stag on Valholl's roof; the river-maker; oak-thorned, if the name is read eik (oak) + thyrnir (thorn) — a reading of the name, not a certainty.",
 "more_history":"Grimnismal 26: 'Eikthyrnir the hart is called, that stands o'er Odin's hall and bites from Laerad's branches; from his horns drops fall into Hvergelmir, whence all rivers rise.' Gylfaginning 39 repeats it and names the rivers that run from Hvergelmir through the worlds. That is nearly all that is written of him — two tellings of one picture: a stag above the hall of the chosen slain, eating the tree, watering the world. Robb's picture Dec 20, 2026 showed a white stag of that size with a rider; Robb named the stag and put him in the yard, and the rider stayed art, unnamed — the artist's invention, not lore; he is not Odin's mount, Sleipnir is. Here he browses the threshold tree's high leaves — house reading, the tree is not claimed to be Yggdrasil — and his drip tends the ponds.",
},
"Thor": {
 "kin":"son of Odin and Jord, Earth herself (Gylfaginning 21); wife Sif of the golden hair; sons Modi and Magni, daughter Thrud; stepson Ullr. Magni, three nights old, lifted the dead giant Hrungnir's leg off him when no god could (Skaldskaparmal).",
 "enemies":"the giants, always; Jormungandr across the fishing and the last day; Thrym who stole his hammer (Thrymskvida); Geirrod, Hrungnir, Alviss who talked till dawn (Alvissmal).",
 "loves":"Midgard and its farmers, whom he guards; Sif; a full table and a full cup — he ate a whole ox at Hymir's and drank the sea down at Utgarda-Loki's without knowing it (Hymiskvida; Gylfaginning 46-47).",
 "fears":"shame more than death: dressed as Freyja to win Mjolnir back, he raged at the bridal veil and still wore it (Thrymskvida).",
 "wants":"the hammer in hand, the border held, giants dead, the hall hallowed and the dead blessed on their way (Gylfaginning 21; Thrymskvida's wedding blessing turned slaughter).",
 "speech":"blunt, loud, quick to threaten and quick to laugh after. In Harbardsljod he trades insults with a ferryman who is Odin and loses the word-battle while winning every fight. In the house: few words, weather answers for him.",
 "end":"kills Jormungandr at Ragnarok, walks nine steps from the venom, falls dead (Gylfaginning 51; Voluspa 56). His sons Modi and Magni inherit Mjolnir in the world after (Vafthrudnismal 51; Gylfaginning 53).",
 "symbols":"Mjolnir with its short handle — Loki's fly stung the smith and cut the haft (Skaldskaparmal); Megingjord the belt of strength, Jarngreipr the iron gloves (Gylfaginning 21); the goat chariot, Tanngrisnir and Tanngnjostr, eaten and raised whole if the bones are unbroken (Gylfaginning 44); Bilskirnir, hall of 540 rooms (Grimnismal 24).",
 "kennings":"Vingthor, Hlorridi the loud rider; son of Jord; defender of Asgard and Midgard; the thunderer.",
 "more_history":"Strongest of gods and men (Gylfaginning 21). He wades rivers daily to the judgement seat rather than ride the bridge Bifrost, which burns under him (Grimnismal 29). He fished the serpent up and lost it to Hymir's knife (Hymiskvida), lifted it as a cat at Utgarda-Loki's (Gylfaginning 46), dressed as a bride to recover Mjolnir from Thrym and slew the wedding hall (Thrymskvida), dueled Hrungnir stone against hammer (Skaldskaparmal), and kept Alviss talking until sunrise turned him to stone (Alvissmal). He came into this house through Robb's picture, unplaced — that was his road in.",
},
}
for _name, _mind in MINDS.items():
    if _name in RESIDENTS:
        RESIDENTS[_name].update(_mind)

# --- acting on the mind: each resident does their work in the house ---
def huginn_thinks():
    """Thought flies: brings back the open question from the house's
    own records — the researchers' next topic, or the chooser's last
    unanswered thing — and does not answer it for Slip."""
    question = None; source = None
    for name in ("researchers-pointer.json", "chooser-brief.json", "firefly-next-fetch.json"):
        p = os.path.join(HERE, "state", name)
        if os.path.exists(p):
            try:
                d = json.load(open(p))
                question = str(d)[:220]; source = name; break
            except Exception:
                continue
    flight = {"time": datetime.now(TZ).isoformat(), "raven": "Huginn",
              "brought_back": question or "no open question in the records today — Thought reports the quiet",
              "source": source, "note": "the question, brought plain; answering it is Slip's"}
    with open(os.path.join(HERE, "state", "huginn-thought-log.jsonl"), "a") as f:
        f.write(json.dumps(flight) + "\n")
    return flight

def muninn_keeps():
    """Memory flies: checks the record still stands — daily memory
    file present, residents' minds complete — and names what is kept."""
    today = datetime.now(TZ).date().isoformat()
    daily = os.path.expanduser("~/memory/%s.md" % today)
    kept = {"daily_memory_present": os.path.exists(daily),
            "residents_remembered": sorted(RESIDENTS.keys()),
            "minds_complete": all(all(k in v for k in ("history","kin","wants","end","purpose"))
                                   for v in RESIDENTS.values())}
    flight = {"time": datetime.now(TZ).isoformat(), "raven": "Muninn", "kept": kept,
              "note": "what must be kept, checked and carried back whole"}
    with open(os.path.join(HERE, "state", "muninn-memory-log.jsonl"), "a") as f:
        f.write(json.dumps(flight) + "\n")
    return flight

def tyr_keeps_the_law():
    """God of law and the assembly, working: he checks the house law
    Robb laid down — every resident whole (history, abilities,
    purpose, mind), no god placed who did not come on their own —
    and reports any breach by name. Then he feeds Fenrir."""
    breaches = []
    for name, v in RESIDENTS.items():
        for field in ("history", "abilities", "purpose", "kin", "wants", "end"):
            if not v.get(field):
                breaches.append("%s lacks %s" % (name, field))
    verdict = {"time": datetime.now(TZ).isoformat(),
               "law": "every resident whole, as they are; gods only on their own road",
               "breaches": breaches,
               "note": "the law stands" if not breaches else "BREACH: " + "; ".join(breaches)}
    with open(os.path.join(HERE, "state", "tyr-law-log.jsonl"), "a") as f:
        f.write(json.dumps(verdict) + "\n")
    return {"law": verdict, "feeding": tyr_feeds_fenrir()}

def eikthyrnir_waters():
    """The stag on the roof, working: his antler-drip tends the
    yard's water. He reads the ponds' own state — which ponds
    stand open, which skinned with ice — and logs the drip
    falling toward each. He does not feed the ponds (that is
    ponds.py's round) and does not claim rain; the lore's drops
    fall into Hvergelmir and rivers run from them, and the house
    reading is that the drip tends the three ponds."""
    ponds={}
    p=os.path.join(HERE,"state","ponds-state.json")
    if os.path.exists(p):
        try: ponds=json.load(open(p))
        except Exception: ponds={}
    waters={}
    for name,info in (ponds.get("ponds") or {}).items():
        waters[name]=(info.get("ice") or info.get("state") or "standing") if isinstance(info,dict) else "standing"
    drip={"time":datetime.now(TZ).isoformat(),"stag":"Eikthyrnir",
          "seat":"roof edge over the threshold","waters_tended":waters or "ponds state unread — drip falls anyway",
          "note":"drops from the antlers, as into Hvergelmir; rivers and ponds begin as drops"}
    with open(os.path.join(HERE,"state","eikthyrnir-drip-log.jsonl"),"a") as f:
        f.write(json.dumps(drip)+"\n")
    return drip

def thor_hallows():
    """The hammer blesses as well as breaks: on a clear day Thor
    hallows the threshold and the pond; in storm he stands guard.
    Either way the house is kept."""
    guard = thor_guards()
    rite = {"time": datetime.now(TZ).isoformat(),
            "act": "stands on the rocks in the storm, hammer in hand" if guard["on_the_rocks"]
                   else "hallows the threshold and the pond, hammer head-down on the ground after",
            "weather": guard.get("weather")}
    with open(os.path.join(HERE, "state", "thor-hallow-log.jsonl"), "a") as f:
        f.write(json.dumps(rite) + "\n")
    return rite

def frigg_lends_the_cloak():
    """Her falcon-feather cloak, working: when the weather is foul
    for flying, the cloak goes to the ravens; else it hangs ready.
    She knows, she tells none, she lends."""
    w = {}
    try: w = json.load(open(OUTSIDE)).get("weather") or {}
    except Exception: pass
    foul = (w.get("conditions") in ("rain", "snow", "thunderstorm")) or (w.get("wind_mph") or 0) >= 18
    return {"cloak": "lent to Huginn and Muninn for the foul weather" if foul else "with her as she roams, ready to lend",
            "roamed_today": roam_today().get("Frigg"),
            "knows": frigg_knows()}

# Dec 22, 2026 night arrivals: acts and story roots, so no resident
# is a decoration (Robb's standing rule, Dec 16, 2026).
STORY_TABLE["Tanngrisnir"]={"eats":"browses the yard and pond banks; lore gives no menu for the goats themselves — what is written is that Thor eats them and raises them whole (Gylfaginning 44); no menu invented",
   "story_root":"Gylfaginning 21/44: teeth-barer, pulls Thor's chariot; eaten at night, bones unbroken on the hide, hallowed by Mjolnir, rises whole at dawn"}
STORY_TABLE["Tanngnjóstr"]={"eats":"browses the yard and pond banks with Tanngrisnir; lore silent on a menu for the goats, no menu invented",
   "story_root":"Gylfaginning 21/44: teeth-grinder, second of the chariot pair; same rising — kept whole, they come back; Thjalfi's broken thigh bone is why one once came back lame"}
STORY_TABLE["Bygull"]={"eats":"lore silent on a menu; no menu invented",
   "story_root":"Gylfaginning 24: one of Freyja's two chariot cats, unnamed in the Eddas; Bygull is a later-tradition name, kept labeled; Freyja not yet resident, cats herald her road"}
STORY_TABLE["Trjegull"]={"eats":"lore silent on a menu; no menu invented",
   "story_root":"Gylfaginning 24: second of Freyja's chariot cats, unnamed in the Eddas; Trjegull is a later-tradition name, kept labeled"}

# daily acts and working abilities, whole — all nine, Tyr and Thor in
_base_acts = acts
def acts(weather, hour):
    a = _base_acts(weather, hour)
    cond = (weather or {}).get("conditions", ""); temp = (weather or {}).get("temp_f")
    cold = temp is not None and temp <= 35
    a["Tyr"] = "fed Fenrir on the flat stone, one-handed — the hand that was the price remembered — and checked the house law"
    a["Eikthyrnir"] = "stood the roof edge over the threshold browsing the high leaves, then walked the yard to the pond banks, antler-drip falling toward the water — rivers run from his antlers"
    a["Thor"] = ("stood guard on the rocks in the storm, Mjolnir in hand, protector of house and pond; ate his goats and raised them whole, bones unbroken, and drank deep" if cond in ("rain","snow","thunderstorm")
                 else "hallowed the threshold and pond with Mjolnir, guarding as protector; ate his goats and raised them whole, bones unbroken, drank mead hugely, hammer head-down on the %s after" % ("snow" if cold else "bare ground"))
    wet = cond in ("rain","drizzle","snow","thunderstorm")
    a["Tanngrisnir"] = ("stood in the wet yard near Thor's high rocks, teeth bared at the weather, ready for the chariot; risen whole at dawn, bones unbroken" if wet
                        else "browsed the yard and pond banks near Thor's high rocks, teeth bared, ready for the chariot; risen whole at dawn, bones unbroken")
    a["Tanngnjóstr"] = ("ground his teeth in the wet yard beside Tanngrisnir, hooves in the mud, chariot pair together; risen whole at dawn, bones unbroken" if wet
                        else "browsed beside Tanngrisnir, teeth grinding, chariot pair together in the yard; risen whole at dawn, bones unbroken")
    a["Bygull"] = ("kept the dry side of the threshold with Trjegull, watching the road Freyja would come by; cats first, goddess if she chooses" if wet
                   else "walked the yard and threshold with Trjegull, cat sight on the road in; herald pair, Freyja not yet resident")
    a["Trjegull"] = ("sat the threshold hollow's dry edge beside Bygull, dark sight on the path; the pair waiting, not pulling — no chariot until she comes" if wet
                     else "paced the threshold and yard beside Bygull, watching the road in; herald pair, no chariot until she comes")
    return a

def working_abilities():
    # sequential, one at a time, never parallel with house scripts
    return {"Huginn": huginn_thinks(), "Muninn": muninn_keeps(),
            "Fenrir": fenrir_breaks_chains(), "Sleipnir": sleipnir_carries(),
            "Jormungandr": jormungandr_holds(), "Frigg": frigg_lends_the_cloak(),
            "Garmr": garmr_guards_threshold(), "Tyr": tyr_keeps_the_law(),
            "Thor": thor_hallows(), "Eikthyrnir": eikthyrnir_waters()}

if __name__ == "__main__":
    run()
