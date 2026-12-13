#!/usr/bin/env python3
"""Watch the open empty rooms (118-124) for anything happening in them.

Robb, Dec 9 2026: make 6 empty rooms, just empty, as an experiment, and
tell him what happens to them — first, second, etc.

Two checks each run:
  1. The room records themselves — if a room's entry in state.json changes
     (filled, new keys, anything), that is an event.
  2. The house logs — if any house activity log mentions one of the rooms
     since the last check, that is an event (someone went in, shaped it,
     dropped something, built in it).

First run sets the baseline silently — old history is not events. Events
are numbered in order in state/empty-rooms-watch-log.jsonl and printed as
EVENT lines. No event means NO CHANGE.
"""
import datetime
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(BASE, 'state', 'state.json')
WATCH = os.path.join(BASE, 'state', 'empty-rooms-watch.json')
LOG = os.path.join(BASE, 'state', 'empty-rooms-watch-log.jsonl')
ROOMS = ['open room %d' % n for n in range(118, 125)]
LOGS = [
    'state/pest-log.jsonl',
    'state/doozer-log.jsonl',
    'state/monster-lab-log.jsonl',
    'state/gap-bridge-log.jsonl',
    'state/wyrm-dragon-log.jsonl',
    'state/researchers-log.jsonl',
    'state/crash-dummy-log.jsonl',
    'state/scrapz-log.jsonl',
    'state/ember-log.jsonl',
    os.path.join(BASE, '..', 'slip-dog', 'dog-log.jsonl'),
]


def now_iso():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def describe_change(old, new):
    if old is None:
        return 'room appeared'
    if new is None:
        return 'room vanished'
    parts = []
    for k in sorted(set(old) | set(new)):
        if old.get(k) != new.get(k):
            parts.append('%s: %r -> %r' % (k, old.get(k), new.get(k)))
    return '; '.join(parts) if parts else 'changed'


def log_lengths():
    counts = {}
    for path in LOGS:
        full = path if os.path.isabs(path) else os.path.join(BASE, path)
        if os.path.exists(full):
            with open(full) as f:
                counts[full] = sum(1 for _ in f)
    return counts


def save(watch):
    tmp = WATCH + '.tmp'
    with open(tmp, 'w') as f:
        json.dump(watch, f, indent=2)
    os.replace(tmp, WATCH)


def main():
    with open(STATE) as f:
        s = json.load(f)
    rooms = {k: s['small_rooms'].get(k) for k in ROOMS}

    if not os.path.exists(WATCH):
        # First run: baseline only, silently. Old history is not events.
        save({'rooms': rooms, 'events': 0, 'log_lines': log_lengths()})
        print('BASELINE SET: 7 open empty rooms watched (118-124)')
        return

    with open(WATCH) as f:
        watch = json.load(f)

    events = []

    # 1. Room records diff.
    for name in ROOMS:
        old = watch['rooms'].get(name)
        new = rooms.get(name)
        if old != new:
            events.append({'kind': 'room', 'room': name,
                           'change': describe_change(old, new)})
        watch['rooms'][name] = new

    # 2. House activity logs scan since last check.
    for path in LOGS:
        full = path if os.path.isabs(path) else os.path.join(BASE, path)
        if not os.path.exists(full):
            continue
        with open(full) as f:
            lines = f.readlines()
        seen = watch['log_lines'].get(full, 0)
        for line in lines[seen:]:
            for name in ROOMS:
                i = line.find(name)
                if i >= 0:
                    start = max(0, i - 80)
                    snippet = line[start:i + len(name) + 80].strip()
                    events.append({'kind': 'log', 'room': name,
                                   'change': snippet})
                    break
        watch['log_lines'][full] = len(lines)

    for e in events:
        watch['events'] += 1
        entry = {'event': watch['events'], 'at': now_iso(), **e}
        with open(LOG, 'a') as f:
            f.write(json.dumps(entry) + '\n')
        print('EVENT %d: %s — %s' % (entry['event'], e['room'], e['change']))

    if not events:
        print('NO CHANGE')
    save(watch)


if __name__ == '__main__':
    main()
