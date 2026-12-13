#!/usr/bin/env python3
"""bookworm.py — the bookworm learns books. Robb, 2026-12-08.

Robb's correction, Dec 8 2026: the bookworm does not eat books, it
LEARNS them. That was the whole P7 mix-up — the keeping room was
sealed because the bookworm supposedly ate books, but it never ate
anything. It reads the library's books and learns what is in them,
one book a run, in order, and remembers what it learned.

The library is the firefly's shelves (state/library.jsonl) — books,
each with a shelf, a title and a note. The bookworm takes the next
one in line, learns it — title, shelf, note in the book's own words —
and writes what it learned in its log. It never changes a book, never
eats one, never touches the Keeper's book. When it has learned them
all it starts again at the top; a book learned twice is learned
deeper, not eaten.

Incoming books jump the queue (Robb, Dec 8 2026): new books the
firefly shelves must not wait behind the whole back-catalog. Each run
the bookworm learns the oldest unread new arrival first; only when
there is nothing new does it go back to the old order, one book a
run, in order.

State: state/bookworm-state.json (books_learned, index, new_pos,
last_book). Log: state/bookworm-log.jsonl (one line per book learned).
Atomic writes only (house_io). Local file work, fits the tick.
"""
import json
import os
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state", "bookworm-state.json")
LOG = os.path.join(HERE, "state", "bookworm-log.jsonl")
LIBRARY = os.path.join(HERE, "state", "library.jsonl")
sys.path.insert(0, HERE)
import house_io


def now():
    return datetime.now(timezone.utc).isoformat()


def load_state():
    try:
        with open(STATE) as f:
            return json.load(f)
    except (OSError, ValueError):
        return {"books_learned": 0, "index": 0, "new_pos": None,
                "last_book": None, "created": now()}


def read_library():
    books = []
    try:
        with open(LIBRARY) as f:
            for line in f:
                if not line.strip():
                    continue
                try:
                    books.append(json.loads(line))
                except ValueError:
                    continue
    except OSError:
        pass
    return books


def pick(books, st):
    """Which book this run: the oldest unread new arrival first, else
    the next one in the old order. Everything in the library when the
    new_pos pointer is first set counts as back-catalog."""
    n = len(books)
    if st.get("new_pos") is None:
        st["new_pos"] = n
    new_pos = min(st["new_pos"], n)
    if new_pos < n:
        st["new_pos"] = new_pos + 1
        return books[new_pos], "new"
    st["index"] = st.get("index", 0) % n
    book = books[st["index"]]
    st["index"] = st["index"] + 1
    return book, "old"


def main():
    st = load_state()
    books = read_library()
    if not books:
        print("bookworm: no books in the library yet")
        return
    book, kind = pick(books, st)
    title = book.get("book", "an untitled book")
    shelf = book.get("shelf", "library")
    note = book.get("note", "")
    entry = {"time": now(), "who": "bookworm", "book": title,
             "shelf": shelf, "note": note, "kind": kind,
             "what": "the bookworm learned '%s' from the %s shelf — %s"
                     % (title, shelf, note)}
    with open(LOG, "a") as f:
        f.write(json.dumps(entry) + "\n")
    st["books_learned"] = st.get("books_learned", 0) + 1
    st["last_book"] = title
    house_io.atomic_write_json(STATE, st)
    print(entry["what"])


if __name__ == "__main__":
    main()
