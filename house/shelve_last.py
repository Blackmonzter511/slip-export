#!/usr/bin/env python3
"""Shelve the tardigrade pack (33) and the Doozer crew (34) — Keeper
statue sweep, 2026-12-06. Last two shelves of the sweep.

Statues were checked by eye before shelving. Tardigrades use Robb's
locked reference image from extra_looks; Doozers are words-locked from
doozer.py (fingerprint null, shelf 4 precedent).
Atomic write only (tmp + os.replace). Never run alongside another writer
of keeping-room.json.
"""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SHELVES = os.path.join(HERE, "state", "keeping-room.json")
BOOK = os.path.expanduser("~/workspace/muse-notes/final-ideas.md")
TARDI_REF = "~/workspace/user/files/Screenshot_20261124_173846_Photos_40_ag8o.jpg"
TARDI_FP = "03038457db274655f0f21d9feaa8f4ae67cb2f417de7cf0d48ffdf87f6367123"
DOOZER_REF = "~/workspace/muse-notes/brain-house/doozer.py"
KEPT = "2026-12-06"

NEW = [
    (
        "The tardigrade pack",
        "The tardigrade pack \u2014 five tardigrades walking a glowing golden thread in a dark tunnel. A pack of five, smart, runs the roads two per loop; living-chain defense: when one is attacked the others link into a living chain.",
        "tardigrade.py, tardigrade pack",
        TARDI_REF, TARDI_FP,
        "~/workspace/imagine_media/media-generation-statue-tardigrades-v1-0-5ffe603e-c406-4452-8b23-66750e500a89.webp",
        "small clay figure group on a wooden shelf in the dark, five tardigrades walking a glowing golden thread",
        "alternates v2 `cf62b403ebfa993616b5c62acb0d3cfd39d1d28329b16aa80c475f365a0541ee` and v3 `2b69c5a733f1e2233cf2dd0a2b262bef6d73bb00e004a3ceda4d42bbcc351292`",
    ),
    (
        "The Doozer crew",
        "The Doozer crew \u2014 twelve Doozers, living in the nooks, working in the walls and crawl spaces. Hardhats, little hammers, wrenches, thread-spools, levels, saws. Building is the point, not the finished thing \u2014 their building skills are beyond human or AI.",
        "doozer.py, Doozer crew",
        DOOZER_REF, None,
        "~/workspace/imagine_media/media-generation-statue-doozers-v1-0-e50fd086-5dc6-486b-9604-add0fa5f5b63.webp",
        "small clay figure group on a wooden shelf, twelve green Doozers with hardhats, hammers, wrenches, levels, saws and thread-spools, building a brick wall",
        "alternates v2 `f2a475a4354744291f1506d6f4559c5edc7f4114afc5ad4a9285a26d7d7cba9f` and v3 `a9ef35dbb7b2bf513796b48cdab4e22c0b743f21c6b2c875bad3c597c6b385c3`",
    ),
]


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
    assert len(shelves) == 32, "expected 32 shelves, found %d" % len(shelves)
    assert sha256(TARDI_REF) == TARDI_FP, "tardigrade reference fingerprint mismatch"
    entries = []
    for i, (final, idea, lives_in, ref, fp, statue, note, alts) in enumerate(NEW):
        shelf_no = 33 + i
        sfp = sha256(statue)
        shelves.append({
            "complete_idea": idea,
            "final": final,
            "fingerprint": fp,
            "kept": KEPT,
            "lives_in": lives_in,
            "reference": ref,
            "shelf": shelf_no,
            "statue": statue,
            "statue_fingerprint": sfp,
            "statue_shelved": KEPT,
        })
        who = final.split(" ")[1] if final.startswith("The ") else final.split(" ")[0]
        if fp:
            ref_bit = "Reference `%s` \u2014 sha256 `%s`. " % (ref, fp)
        else:
            ref_bit = "Words-locked, reference `%s` (no fingerprint, shelf 4 precedent). " % ref
        entries.append(
            "\n- **2026-12-06, Keeper statue sweep \u2014 %s shelved, shelf %d:** %s "
            "%sShelved `%s` \u2014 sha256 `%s` (%s); %s."
            % (who, shelf_no, idea.split(". ")[0] + ".", ref_bit,
               statue, sfp, note, alts)
        )
    tmp = SHELVES + ".tmp"
    with open(tmp, "w") as f:
        json.dump(data, f, indent=1)
    os.replace(tmp, SHELVES)
    with open(SHELVES) as f:
        check = json.load(f)
    assert len(check["shelves"]) == 34, "shelf count mismatch after write"
    assert [s["shelf"] for s in check["shelves"]] == list(range(1, 35)), "shelf numbers off"
    with open(BOOK, "a") as f:
        f.write("".join(entries) + "\n")
    print("OK \u2014 shelves 33-34 live, book entries added")
    for s in check["shelves"][32:]:
        print(s["shelf"], "|", s["final"], "| statue fp:", s["statue_fingerprint"][:12])


if __name__ == "__main__":
    main()
