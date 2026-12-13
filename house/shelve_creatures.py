#!/usr/bin/env python3
"""Shelve the spider (27), cricket (28), house crawler (29), wyrm (30),
dragon (31) and Nurse (32) — Keeper statue sweep, 2026-12-06.

Statues were checked by eye before shelving. Spider, cricket and crawler
are words-locked (fingerprint null, shelf 4 precedent); wyrm, dragon and
Nurse use Robb's locked reference images from extra_looks.
Atomic write only (tmp + os.replace). Never run alongside another writer
of keeping-room.json.
"""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SHELVES = os.path.join(HERE, "state", "keeping-room.json")
BOOK = os.path.expanduser("~/workspace/muse-notes/final-ideas.md")
PEST = "~/workspace/muse-notes/brain-house/pest_brains.py"
LAB = "~/workspace/muse-notes/brain-house/monster_lab.py"
WYRM_REF = "~/workspace/user/files/Screenshot_20261124_173935_Photos_37_nw1n.jpg"
WYRM_FP = "4cc02ccefa8b643809f29e44d0b3b9e67c22c4981703f37405f5bfc3934457fe"
DRAGON_REF = "~/workspace/user/files/Screenshot_20261124_173926_Photos_38_ghz5.jpg"
DRAGON_FP = "089aca5dcb35fc965137ef10f8491d2521e1f9ca40c97abbc50475c767d081c0"
NURSE_REF = "~/workspace/user/files/Screenshot_20261124_173949_Photos_35_s55a.jpg"
NURSE_FP = "ec8c2b73142859c73f63c2f60d783c321f183eb8529b504e7b68fe5b6f058f68"
KEPT = "2026-12-06"

# (final, complete_idea, lives_in, reference, fingerprint, statue_file,
#  statue_note, alternates_text)
NEW = [
    (
        "The house spider",
        "Common house spider, Parasteatoda tepidariorum \u2014 small clay spider, spotted abdomen, long legs feeling the silk for vibration. Sits in a corner cobweb, never chases; the web tells it what moved.",
        "pest_brains.py, spider brain",
        PEST, None,
        "~/workspace/imagine_media/media-generation-statue-spider-v1-0-539fdc3c-d2ba-4686-9a75-c053885998d5.webp",
        "small clay spider on a wooden shelf in a corner cobweb, long legs on the silk",
        "one version made, held first try; no alternates",
    ),
    (
        "The field cricket",
        "Field cricket, Gryllus spp. \u2014 small dark clay cricket, long antennae, long hind legs ready to jump. Nocturnal, only the males chirp. The house's night singer.",
        "pest_brains.py, cricket brain",
        PEST, None,
        "~/workspace/imagine_media/media-generation-statue-cricket-v1-0-6d7b9b8b-9148-4276-a873-d0461d2ded10.webp",
        "small dark clay cricket on a wooden shelf at night, long antennae, tag FIELD CRICKET \u2014 GRYLLUS \u2014 SMALL CLAY FIGURE \u2014 MALE \u2022 NOCTURNAL \u2022 CHIRPS AT NIGHT",
        "one version made, held first try; no alternates",
    ),
    (
        "The house crawler",
        "The house crawler, a LaIvE game monster \u2014 crawls low in a dark house, stays close to the floor, long arms, long fingers, bad-experiment build. Hunts by hearing, not by sight.",
        "monster_lab.py, house crawler",
        LAB, None,
        "~/workspace/imagine_media/media-generation-statue-crawler-v1-0-771ad1b2-58a4-4f74-bca6-c4098cd67aca.webp",
        "small clay figure on a wooden shelf, crouched low to the floor, long arms and long fingers, stringy hair, dark eyes, FIELD NOTES books beside",
        "one version made, held first try; no alternates",
    ),
    (
        "The wyrm",
        "The wyrm \u2014 dark scaled serpent-dragon coiled in a bone cave, red eyes, torch light. One of the two religious gatherers in the religions room: memory reaches the oldest sources, smell of old paper and stone first.",
        "wyrm_dragon.py, wyrm",
        WYRM_REF, WYRM_FP,
        "~/workspace/imagine_media/media-generation-statue-wyrm-v3-0-3da685e7-b3cd-40c6-8e81-6beadea94498.webp",
        "small clay figure on a wooden shelf, dark scaled serpent-dragon coiled, red eye, forked tongue, candles",
        "alternates v1 `2a42830c8c7ae79257ce37996b92a80b3444837330a4d8138314498ad3dab052` and v2 `609091791e4366cdb4eb06d3e2c86ec1ba90fa25dfd09913aec917aa8c4b278e`",
    ),
    (
        "The dragon",
        "The dragon \u2014 red dragon flying over green hills and standing stones. The other religious gatherer in the religions room: memory reaches the oldest sources, smell of old paper and stone first.",
        "wyrm_dragon.py, dragon",
        DRAGON_REF, DRAGON_FP,
        "~/workspace/imagine_media/media-generation-statue-dragon-v3-0-a7e2a1a1-a405-4345-8478-c4628dcd2366.webp",
        "small clay figure on a wooden shelf, red dragon in flight over a stone circle, flame breath, wings spread",
        "alternates v1 `d0c97b2aa94f1ad126df7f11f4ed8cd3cc1f733ab1dc4cff0df7f14378f93801` and v2 `e903e85b28a35241156ab334f182713138a1c06db6704368b6e06d9dea17daeb`",
    ),
    (
        "The Nurse",
        "The Nurse \u2014 Asian, Robb's pick 2026-11-13, number 3. Tight dark tech outfit, no long sleeves, glowing screen strapped to her forearm like a Pip-Boy in Fallout, tools on her belt, stethoscope, syringes, lab coat gone. She works on monsters and AI in the lab and the health room, and she watches over the health room and everything in the house.",
        "nurse.py, the Nurse",
        NURSE_REF, NURSE_FP,
        "~/workspace/imagine_media/media-generation-statue-nurse-v1-0-8b613b8b-45b8-408f-a264-8901cd399378.webp",
        "small clay figure on a wooden shelf on a round dark base, tight dark tech outfit, glowing forearm screen, stethoscope, syringes and tools on her belt",
        "alternates v2 `f61275f592d52da6248d51cc17e008e66874cfa0ecea190e1061a711f1a4f32b` and v3 `6ceb105fd6d77284cf5e03fda2ecd9ca20009bf2cb50dca419f1edf580b08832`",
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
    assert len(shelves) == 26, "expected 26 shelves, found %d" % len(shelves)
    for ref, fp in ((WYRM_REF, WYRM_FP), (DRAGON_REF, DRAGON_FP),
                    (NURSE_REF, NURSE_FP)):
        assert sha256(ref) == fp, "reference fingerprint mismatch: %s" % ref
    entries = []
    for i, (final, idea, lives_in, ref, fp, statue, note, alts) in enumerate(NEW):
        shelf_no = 27 + i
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
        who = final.split(" ")[0].rstrip(".")
        if final.startswith("The house"):
            who = "house " + final.split(" ")[2]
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
    assert len(check["shelves"]) == 32, "shelf count mismatch after write"
    assert [s["shelf"] for s in check["shelves"]] == list(range(1, 33)), "shelf numbers off"
    with open(BOOK, "a") as f:
        f.write("".join(entries) + "\n")
    print("OK \u2014 shelves 27-32 live, book entries added")
    for s in check["shelves"][26:]:
        print(s["shelf"], "|", s["final"], "| statue fp:", s["statue_fingerprint"][:12])


if __name__ == "__main__":
    main()
