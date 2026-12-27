#!/usr/bin/env python3
"""Outside the house — night and day. Robb, 2026-12-13: "now we need
night and day outside the house." The window in open room 123 looks out;
this is what it looks out on. Real clock, Robb's timezone: day, night,
dawn, dusk, and where the moon stands (PhasE keeps the phase itself).
Writes only its own state/log; never touches state.json."""
import json, os, sys, urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import house_io
STATE=os.path.join(HERE,"state","outside-state.json")
LOG=os.path.join(HERE,"state","outside-log.jsonl")
TZ=ZoneInfo("America/New_York")
def phase_of_day(h):
    if 5<=h<7: return "dawn"
    if 7<=h<17: return "day"
    if 17<=h<19: return "dusk"
    return "night"

CODES={0:"clear",1:"mostly clear",2:"partly cloudy",3:"overcast",45:"fog",48:"fog",51:"light drizzle",53:"drizzle",55:"heavy drizzle",61:"light rain",63:"rain",65:"heavy rain",71:"light snow",73:"snow",75:"heavy snow",77:"snow grains",80:"light showers",81:"showers",82:"heavy showers",85:"snow showers",86:"snow showers",95:"thunderstorm",96:"thunderstorm with hail",99:"thunderstorm with hail"}
def weather():
    """Robb real weather, Pine Knot KY (Robb said Dec 16, 2026: use Pine Knot KY as weather) — same rain, snow, cold, hot as his.
    Sounds and seasons for the house to think with. Robb, 2026-12-13."""
    try:
        url="https://api.open-meteo.com/v1/forecast?latitude=36.662&longitude=-84.434&current=temperature_2m,weather_code,wind_speed_10m&temperature_unit=fahrenheit&wind_speed_unit=mph&timezone=America%2FNew_York"
        with urllib.request.urlopen(url,timeout=10) as r: cur=json.load(r)["current"]
        code=cur.get("weather_code"); temp=cur.get("temperature_2m")
        return {"conditions":CODES.get(code,f"code {code}"),"temp_f":temp,"source":"open-meteo Pine Knot fetch",
                "wind_mph":cur.get("wind_speed_10m"),
                "feel":"cold" if temp is not None and temp<40 else "cool" if temp is not None and temp<60 else "warm" if temp is not None and temp<80 else "hot",
                "sound":"rain on the roof" if code in (51,53,55,61,63,65,80,81,82) else "thunder" if code in (95,96,99) else "snow quiet" if code in (71,73,75,77,85,86) else "wind" if (cur.get("wind_speed_10m") or 0)>12 else "still air"}
    except Exception as e:
        try:
            last=json.load(open(STATE)).get("weather") or {}
            if last.get("conditions") and last["conditions"]!="unknown":
                last=dict(last); last["stale"]=True; return last
        except Exception: pass
        return {"conditions":"unknown","error":str(e)[:80]}

def reactions(w, pod):
    """Sounds heard throughout the house; things in it feel the weather
    and react accordingly. Robb, 2026-12-13."""
    cond=(w or {}).get("conditions",""); feel=(w or {}).get("feel","")
    r={}
    if "rain" in cond or "drizzle" in cond or "shower" in cond:
        r={"Patch":"listens to rain on the roof, ears up at thunderless patter",
           "mouse":"stays in the wall void, dry",
           "Grindoz":"tarps the machines, hauls under cover",
           "Demoz":"love it — wet fences, slick climbs, chaos weather",
           "lab monsters":"swamp kinds stir; dry kinds pull deeper inside",
           "BrainerZ":"watch rain ring the island water",
           "Ember":"lanterns burn steadier against the wet dark",
           "moon-shell grazer":"shell sheds rain like a roof, grazes slow",
           "ravens":"hunker in the eaves, feathers fluffed",
           "fireflies":"do not go out in rain — wings wet, light drowned; they wait in the library and seek Ember\u2019s lantern heat when the rain eases",
           "researchers":"windows fogged, writing by lantern light"}
    elif "snow" in cond:
        r={"Patch":"nose to the cold air at the door","mouse":"nests deep, gnaw post close",
           "Grindoz":"chains on the rigs","Demoz":"snowball ambush weather",
           "lab monsters":"fur and shell kinds out, thin kinds in",
           "BrainerZ":"island goes white and quiet","Ember":"lanterns against the white dark",
           "moon-shell grazer":"snow settles on the shell, melts in moon-shaped patches",
           "ravens":"black on white, watching"}
    elif "thunder" in cond:
        r={"Patch":"barks at thunder, then listens","mouse":"deep in the void",
           "Grindoz":"ground the tall rigs","Demoz":"howl back at the sky",
           "lab monsters":"wall creeper feels every boom through the walls",
           "BrainerZ":"huddle under the ring","Ember":"lanterns swing, flames hold",
           "moon-shell grazer":"stands still, shell ringing faint",
           "ravens":"ride the wind between strikes"}
    elif feel=="hot":
        r={"Patch":"shade and water bowl","mouse":"slow in the walls",
           "Grindoz":"work early, rest midday","Demoz":"siesta, then night chaos",
           "lab monsters":"swamp kinds wallow","BrainerZ":"in the island water",
           "Ember":"lanterns low, heat enough","moon-shell grazer":"waits for moonlight cool",
           "ravens":"beaks open, wings spread"}
    elif feel=="cold":
        r={"Patch":"curls tight, tail over nose","mouse":"nest of wool scraps",
           "Grindoz":"fires in barrels","Demoz":"steal warmth, cause drafts",
           "lab monsters":"pile together for heat","BrainerZ":"huddle pile",
           "Ember":"every lantern lit, house warm at the edges",
           "moon-shell grazer":"breath fogs, shell frosted",
           "ravens":"fluffed round as balls",
           "fireflies":"too cold to fly far; short hops, then back to lantern heat to warm their light",
           "researchers":"ink thick, fingers slow, tea going cold"}
    else:
        r={"Patch":"easy weather, patrol as usual","crews":"work and war as usual",
           "lab monsters":"scout wide","Ember":"rounds as usual"}
    if pod=="night":
        snd=(w or {}).get("sound","still air")
        r["house"]=f"night sounds carry — {snd}, drip, clocks, Patch breathing"
    elif pod=="day": r["house"]="day sounds — work, war, wings, water"
    return r

def drives(w):
    """Feelings of weather: cold seeks warm, hot seeks cool and water,
    wet seeks dry or revels. Needs that move creatures. Robb, 2026-12-13."""
    cond=(w or {}).get("conditions",""); feel=(w or {}).get("feel","")
    if feel=="cold":
        return {"need":"warmth","seek":"Ember's lanterns, barrel fires, piles of each other, furs in room 123",
                "who_moves":"mouse to the wool, BrainerZ to the huddle, monsters to the pile, Patch to the rug"}
    if feel=="hot":
        return {"need":"cool and water","seek":"shade, island water, the drip in room 123, stone floors",
                "who_moves":"swamp kinds to water, crews to shade, grazer waits for night"}
    if "rain" in cond or "drizzle" in cond or "shower" in cond:
        return {"need":"dry, or wet on purpose","seek":"eaves, voids, tarps — or out in it, for swamp kinds and Demoz",
                "who_moves":"mouse in, ravens under, Demoz out, swamp monsters stirring toward water"}
    if "snow" in cond:
        return {"need":"warmth and stores","seek":"nests, piles, lantern light, seed and scrap laid by",
                "who_moves":"everyone closer together; ScrapZ checks the pile"}
    if "thunder" in cond:
        return {"need":"shelter and listening","seek":"low rooms, deep voids, under the ring",
                "who_moves":"Patch to the door, wall creeper to the wall, all ears up"}
    return {"need":"none pressing","seek":"the day's work","who_moves":"everyone as usual"}

def snow_cover(w, prev):
    """Snow on the ground is weather, not a fixed picture. Robb,
    Dec 20, 2026: "They no snow outside here anymore guess your
    weather is off" — it had melted while the house still said
    snow. Falling snow lays cover; a warm clear read melts it;
    otherwise yesterday's ground stands."""
    cond=(w or {}).get("conditions",""); temp=(w or {}).get("temp_f")
    if "snow" in cond: return True
    if temp is not None and temp>=42: return False
    if temp is not None and temp>=40 and cond in ("clear","mostly clear","partly cloudy"): return False
    if isinstance(prev.get("snow_cover"),bool): return prev["snow_cover"]
    return "snow on the ground" in str(prev.get("snow",""))

def run():
    now=datetime.now(TZ)
    pod=phase_of_day(now.hour)
    moon={}
    try: moon=json.load(open(os.path.join(HERE,"state","phase-state.json")))
    except Exception: pass
    prev={}
    try: prev=json.load(open(STATE))
    except Exception: pass
    w=weather()
    snow=snow_cover(w,prev)
    if snow:
        ground="snow-covered ground, pond at the bottom of the slope, geese on the water, mist off the water — Robb's snow, from his photos Dec 16, 2026"
        snow_txt="snow on the ground outside the house, on the picnic table, on the path to the pond"
        residents="Fenrir bound on the snowy bank, Sleipnir standing in the snow with all eight legs, Jormungandr in his ring in the pond, Huginn and Muninn over the water — they live outside now (Robb, Dec 16, 2026)."
    else:
        ground="bare wet ground, snow melted, pond at the bottom of the slope, geese on open water — Robb reported no snow outside Dec 20, 2026; house weather follows his ground"
        snow_txt="no snow — melted; bare wet ground, mud on the path to the pond"
        residents="Fenrir bound on the bare bank, Sleipnir standing on wet ground with all eight legs, Jormungandr in his ring in the pond, Huginn and Muninn over the water — they live outside now (Robb, Dec 16, 2026)."
    entry={"time":now.isoformat(),"outside":pod,
           "light":"moonlight" if pod=="night" else "sunlight" if pod=="day" else "half-light",
           "moon_phase":(moon.get("last_moon") or {}).get("phase"),
           "weather":w,"reactions":reactions(w,pod),"drives":drives(w),
           "weather_place":"Pine Knot, KY — Robb's weather (he said so Dec 16, 2026)",
           "ground":ground,"snow":snow_txt,"snow_cover":snow,
           "outside_residents":residents,
           "note":"outside the house — what the window in open room 123 looks out on"}
    house_io.atomic_write_json(STATE,entry)
    with open(LOG,"a") as f: f.write(json.dumps(entry)+"\n")
    print(json.dumps(entry)); return entry
if __name__=="__main__": run()
