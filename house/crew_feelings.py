#!/usr/bin/env python3
"""crew_feelings.py — Monzter, Dec 24 2026, watching crew war videos:
both crews happy and laughing at the end is wrong — "if they dont
have the feeling of win or lose in them they have no reason to fight
the war."

So the crews carry feelings now, and the feelings drive the war:
- Every fight has a stake that changes hands (ground, banner,
  supplies, route, shop, machine part, pride, the medicine chest).
- Winner: pride up, anger cools, boasting. They can laugh.
- Loser: pride down, anger and shame up, and a GRUDGE is set —
  what was taken, who took it. The grudge is the reason for the
  next fight: a crew carrying a grudge raids harder to take it
  back (see war_doctrine flagship raid odds).
- A crew that takes back what it lost settles that grudge.
- Loss is real without killing. No-death law unchanged.
- Never both crews grinning like it cost nothing.

State: state/crew-feelings-state.json. Log: state/crew-feelings-log.jsonl.
Sequential house scripts only — never run in parallel with other
state writers.
"""
import json, os, sys
from datetime import datetime, timezone
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import house_io
STATE = os.path.join(HERE, 'state', 'crew-feelings-state.json')
LOG = os.path.join(HERE, 'state', 'crew-feelings-log.jsonl')
CREWS = ('Grindoz', 'Demoz')

def _blank():
    return {c: {'pride': 5, 'anger': 0, 'shame': 0, 'wins': 0,
                'losses': 0, 'grudge': None, 'last': None}
            for c in CREWS}

def load():
    if os.path.exists(STATE):
        try:
            st = json.load(open(STATE))
            for c in CREWS:
                st.setdefault(c, _blank()[c])
            return st
        except Exception:
            pass
    return _blank()

def _clamp(v):
    return max(0, min(10, v))

def record_result(winner, loser, stake, how=''):
    """One fight, one stake, feelings both sides. Returns the
    feeling lines for the event record / video brief."""
    if winner not in CREWS or loser not in CREWS or winner == loser:
        return {}
    st = load()
    w, l = st[winner], st[loser]
    settled = bool(w.get('grudge') and
                   w['grudge'].get('against') == loser)
    w['wins'] += 1
    w['pride'] = _clamp(w['pride'] + 2)
    w['anger'] = _clamp(w['anger'] - 2)
    w['shame'] = _clamp(w['shame'] - 1)
    if settled:
        w['grudge'] = None
    w['last'] = {'result': 'won', 'stake': stake, 'against': loser,
                 'settled_grudge': settled}
    l['losses'] += 1
    l['pride'] = _clamp(l['pride'] - 2)
    l['anger'] = _clamp(l['anger'] + 3)
    l['shame'] = _clamp(l['shame'] + 2)
    l['grudge'] = {'against': winner, 'stake': stake,
                   'since': datetime.now(timezone.utc).isoformat()}
    l['last'] = {'result': 'lost', 'stake': stake, 'against': winner}
    house_io.atomic_write_json(STATE, st)
    win_feel = (f"{winner} proud and boasting"
                + (", grudge settled — they took it back" if settled
                   else f", {stake} theirs now"))
    lose_feel = (f"{loser} angry and ashamed, pride hurt, "
                 f"already wanting {stake} back — that wanting "
                 f"is the next fight")
    rec = {'time': datetime.now(timezone.utc).isoformat(),
           'winner': winner, 'loser': loser, 'stake': stake,
           'how': how, 'winner_feeling': win_feel,
           'loser_feeling': lose_feel,
           'state': {c: {k: st[c][k] for k in
                         ('pride', 'anger', 'shame', 'wins', 'losses')}
                     for c in CREWS}}
    house_io.append_jsonl(LOG, rec)
    return {'winner_feeling': win_feel, 'loser_feeling': lose_feel,
            'stake': stake}

def grudge_drive(crew):
    """How hard a crew fights to take back what it lost: 0.0 calm,
    up to +0.25 when anger and shame are both high. Used to lift
    raid odds — feeling changes outcomes, not just faces."""
    st = load().get(crew, {})
    if not st.get('grudge'):
        return 0.0
    return min(0.25, 0.03 * st.get('anger', 0) +
               0.02 * st.get('shame', 0))

def mood_line(crew):
    st = load().get(crew, {})
    g = st.get('grudge')
    if g:
        return (f"{crew}: pride {st.get('pride')}, anger "
                f"{st.get('anger')}, shame {st.get('shame')} — "
                f"grudge against {g['against']} over {g['stake']}")
    return (f"{crew}: pride {st.get('pride')}, anger "
            f"{st.get('anger')}, shame {st.get('shame')} — no grudge")

if __name__ == '__main__':
    for c in CREWS:
        print(mood_line(c))
