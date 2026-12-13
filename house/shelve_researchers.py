#!/usr/bin/env python3
"""Shelve the five original researchers (shelves 15-19) — Keeper statue sweep, 2026-12-06.

Statues were checked by eye before shelving. Reference for all five is the
locked five-researcher grid image (extra_looks in keeping-room.json).
Atomic write only (tmp + os.replace). Never run alongside another writer
of keeping-room.json.
"""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SHELVES = os.path.join(HERE, "state", "keeping-room.json")
BOOK = os.path.expanduser("~/workspace/muse-notes/final-ideas.md")
GRID = "~/workspace/imagine_media/media-generation-researchers-five-grid-borg-pal-0-2990ceea-5c7a-465f-a5e0-9c6d430c4020.jpg"
GRID_FP = "aab4620dc01c2a3029e785c2cc28c5cedd6332ae45c13e656376cb13930dab5d"
KEPT = "2026-12-06"

# (final, complete_idea, lives_in, statue_file, statue_note)
NEW = [
    (
        "FauNa \u2014 the fauna researcher",
        "Dead pale, half-face implant, glowing orange ocular. Field kit and notebook that never closes. First researcher, room 111, seeing district \u2014 keeps every animal of the earth and water, present day, and what each one does.",
        "researchers.py, fauna researcher (FauNa), room 111",
        "~/workspace/imagine_media/media-generation-statue-fauna-v1-0-6dd2c201-f2fa-406c-9d82-c332116cf825.webp",
        "small clay figure on a wooden shelf, plaque FAUNA \u2014 FIRST RESEARCHER \u2014 001, open notebook with animal sketches",
    ),
    (
        "FloRa \u2014 the flora researcher",
        "Dead pale, half-face implant, glowing green ocular. Seed packets and cutting jars on her back, chest screen showing what each plant is for. Second researcher, room 112, senses district \u2014 keeps every plant of the land and water, present day, and what each one is for.",
        "researchers.py, flora researcher (FloRa), room 112",
        "~/workspace/imagine_media/media-generation-statue-flora-v1-0-5cd8341f-5422-46b9-888a-a464afde2b11.webp",
        "small clay figure on a wooden shelf, moss and vines, chest screen showing calendula and basil, seed packets and cutting jars",
    ),
    (
        "FosSil \u2014 the fossil researcher",
        "Dead pale, half-face implant, glowing blue ocular. Brush for an arm, chisel for a hand, bones on the bench. Third researcher, room 113, memory district \u2014 digs up what used to exist and puts each one back together on the bench.",
        "researchers.py, fossil researcher (FosSil), room 113",
        "~/workspace/imagine_media/media-generation-statue-fossil-v2-0-1f34d920-7399-464a-9184-248293e11c78.webp",
        "small clay figure on a wooden shelf, brush for an arm, chisel in hand, bones on the base, tag FOSSIL \u2014 003 \u2022 THIRD RESEARCHER",
    ),
    (
        "LorE \u2014 the lore researcher",
        "Dead pale, half-face implant, glowing blue ocular, chest screen. A storyteller's voice in a machine chest, a shelf of books that were never written in this world behind. Fourth researcher, room 114, dreaming district \u2014 keeps every fictional plant and animal, and the story behind each one.",
        "researchers.py, lore researcher (LorE), room 114",
        "~/workspace/imagine_media/media-generation-statue-lore-v2-0-d8d3e06f-3870-4d5b-bbc9-4e589db25048.webp",
        "small clay figure on a wooden shelf, braided hair, glowing blue chest screen, books behind: TALES OF THE NEVER WRITTEN, EMPTY CODICES VOL. III, DREAMS WE NEVER RECORDED",
    ),
    (
        "ComicCatcher \u2014 the comic researcher",
        "Dead pale, purple glowing glasses. Longbox in one hand, pen that never runs dry in the other, comic shelves behind. Fifth researcher, room 115, seeing district \u2014 keeps the record on comics: title, artist, writer, story, year, what it did. LOCKDOWN and LaIvE live here too, on their own shelf.",
        "researchers.py, comic researcher (ComicCatcher), room 115",
        "~/workspace/imagine_media/media-generation-statue-comiccatcher-v1-0-4d4b8392-85a3-4848-bcef-37b231107ffa.webp",
        "small clay figure on a wooden shelf, purple glowing glasses, open longbox of comics in one hand, pen in the other, comic shelves behind",
    ),
]

ALT = {
    "FauNa": ("30614f4a99de78645018caa3fc17e5b22a3671a4e968f87bae27335fa5e8ca9e",
              "14530a73f45470f6ea8483e1ab832c0c297cd6c8f6ef67a1a81f718649db472e"),
    "FloRa": ("e36c86d8c0fabf0d86494cce27e37a720e3236c63f88a5adb4b160bd2dfbf203",
              "f75d5fbc0909515686ccfafe068ad794d89c050469e81d9e657ef886c427585d"),
    "FosSil": ("176f97cab0a9cdad1a9c16782deb52a29d004620d450a9fd2e9f6a58b6e1301b",
               "07a4a6e05546c1b9f4bacb6194b332935e145bc6e92cb11e501233ef7ffe7c61"),
    "LorE": ("b74e605582192ec351eddfb6ec7c01f99469242f0ccd5bd428df35c146921ea3",
             "837e30b5de9f9e62f27e9a377085d9195a70615bcec700028a146f33cc286445"),
    "ComicCatcher": ("36ace6a66a7c67405e5d2532d2c6ac8f7370e135aaf38f183880ed1f7b929260",
                     "635e3b11fd0f4fdbb0b59e0990da977b41d12e3b564e9973943f89515cd75dc6"),
}


def sha256(path):
    h = hashlib.sha256()
    with open(os.path.expanduser(path), "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    with open(SHELVES) as f:
        data = json.load(f)
    shelves = data["shelves"]
    assert len(shelves) == 14, "expected 14 shelves, found %d" % len(shelves)
    assert sha256(GRID) == GRID_FP, "grid reference fingerprint mismatch"
    entries = []
    for i, (final, idea, lives_in, statue, note) in enumerate(NEW):
        shelf_no = 15 + i
        fp = sha256(statue)
        shelves.append({
            "complete_idea": idea,
            "final": final,
            "fingerprint": GRID_FP,
            "kept": KEPT,
            "lives_in": lives_in,
            "reference": GRID,
            "shelf": shelf_no,
            "statue": statue,
            "statue_fingerprint": fp,
            "statue_shelved": KEPT,
        })
        who = final.split(" ")[0]
        a1, a2 = ALT[who]
        entries.append(
            "\n- **2026-12-06, Keeper statue sweep \u2014 %s shelved, shelf %d:** %s "
            "Reference `%s` \u2014 sha256 `%s`. Shelved `%s` \u2014 sha256 `%s` "
            "(%s); alternates v2 `%s` and v3 `%s`. All three held the grid reference."
            % (who, shelf_no, idea.split(". ")[0] + ".", GRID, GRID_FP,
               statue, fp, note, a1, a2)
        )
    tmp = SHELVES + ".tmp"
    with open(tmp, "w") as f:
        json.dump(data, f, indent=1)
    os.replace(tmp, SHELVES)
    with open(SHELVES) as f:
        check = json.load(f)
    assert len(check["shelves"]) == 19, "shelf count mismatch after write"
    assert [s["shelf"] for s in check["shelves"]] == list(range(1, 20)), "shelf numbers off"
    with open(BOOK, "a") as f:
        f.write("".join(entries) + "\n")
    print("OK \u2014 shelves 15-19 live, book entries added")
    for s in check["shelves"][14:]:
        print(s["shelf"], "|", s["final"], "| statue fp:", s["statue_fingerprint"][:12])


if __name__ == "__main__":
    main()
