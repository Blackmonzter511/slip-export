#!/usr/bin/env python3
"""Shelve the BrainerZ (shelves 20-24), the mouse (25) and the moth (26)
— Keeper statue sweep, 2026-12-06.

Statues were checked by eye before shelving. BrainerZ reference is the
BrainerZ Watch page (colors + round bodies live there); mouse and moth
are words-locked from pest_brains.py (fingerprint null, shelf 4 precedent).
Atomic write only (tmp + os.replace). Never run alongside another writer
of keeping-room.json.
"""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SHELVES = os.path.join(HERE, "state", "keeping-room.json")
BOOK = os.path.expanduser("~/workspace/muse-notes/final-ideas.md")
WATCH = "~/workspace/ts-spaces/brainerz-watch/index.html"
WATCH_FP = "146382cbe09a799d973991d26e91360e7dc03d470daa44cdd8582b5e5b539fe7"
PEST = "~/workspace/muse-notes/brain-house/pest_brains.py"
KEPT = "2026-12-06"

# (final, complete_idea, lives_in, reference, fingerprint, statue_file,
#  statue_note, alternates_text)
NEW = [
    (
        "Pip \u2014 Brainer on the island",
        "Small round-bodied creature, burnt orange, two dark eyes, a small mouth. Holds a small wooden block in both hands. First to move, first to try. Brainer on the island, room 116 \u2014 no job, no goal, just playing with the ball, the blocks, the ring and the stick.",
        "brainerz.py, Brainer (Pip), island room 116",
        WATCH, WATCH_FP,
        "~/workspace/imagine_media/media-generation-statue-pip-v2-0-144d841c-1db8-400e-ac0b-f5c3116f3673.webp",
        "small clay figure on a wooden shelf, brass plaque PIP \u2014 BRAINER \u2022 ISLAND \u2022 FIRST TO MOVE, FIRST TO TRY, holding a wooden block",
        "alternates v1 `a4d68927f27e313e38a0307b737fe52b82b8c39ebfb0686099852b8ff934690d` and v3 `cc0e4df133e328e54769c341382b491add8869017cf9b33b66d6430490d3ecc7`",
    ),
    (
        "Bop \u2014 Brainer on the island",
        "Small round-bodied creature, golden yellow, two dark eyes, a small mouth. Hands out in front of it mid-toss. Hands first, thinks with them. Brainer on the island, room 116.",
        "brainerz.py, Brainer (Bop), island room 116",
        WATCH, WATCH_FP,
        "~/workspace/imagine_media/media-generation-statue-bop-v2-0-cd14ed06-6ccd-4dd2-8492-4cb23450c3bb.webp",
        "small clay figure on a wooden shelf, hands out mid-toss, tag BOP \u2014 BRAINER // ISLAND // BRAIN-HOUSE, little island diorama beside",
        "alternates v1 `5a22db5ac1c8271c8d724a4b51fccbe75110dd8ad20a853ffc2afd6e709d0a9d` and v3 `c03738be0fcd16a99a3436348d4dbc24df57baae83e900874b74f124e349e733`",
    ),
    (
        "Zib \u2014 Brainer on the island",
        "Small round-bodied creature, blue, two dark eyes, a small mouth. Standing still and watching, head turned to one side. Watches, then does what it saw. Brainer on the island, room 116.",
        "brainerz.py, Brainer (Zib), island room 116",
        WATCH, WATCH_FP,
        "~/workspace/imagine_media/media-generation-statue-zib-v1-0-ed0d9bca-aa24-4445-810d-a5c4548f4091.webp",
        "small clay figure on a wooden shelf, head turned watching, notes ZIB \u2014 BRAINER \u2014 WATCHER and OBSERVATIONS \u2014 HE WATCHES, THEN DOES WHAT HE SAW",
        "alternate v2 `d3d773a62c183511a19ddc0d6e8baed592c22c8a42053f978ef652db363c8b6d`; v3 drifted (antennae on its head \u2014 not the BrainerZ look) and was not shelved",
    ),
    (
        "Mib \u2014 Brainer on the island",
        "Small round-bodied creature, green, two dark eyes, a small mouth. Stacking two small wooden blocks one on the other. Builds little, patient with it. Brainer on the island, room 116.",
        "brainerz.py, Brainer (Mib), island room 116",
        WATCH, WATCH_FP,
        "~/workspace/imagine_media/media-generation-statue-mib-v1-0-fcb17d15-b76d-4193-b594-d4dfaf438fc1.webp",
        "small clay figure on a wooden shelf, stacking three wooden blocks, tag BRAIN-HOUSE \u2022 ISLAND, little brain-house beside",
        "alternates v2 `f253b39541a22636206939256f6064d7244521a342d35abac8ea7b4dadfd52c0` and v3 `d2195592fa164536c904056366c747d2516f6195991e2488b7b6871e2b5b3a7c`",
    ),
    (
        "Lou \u2014 Brainer on the island",
        "Small round-bodied creature, mauve purple-pink, two dark eyes, a small mouth. Sitting down resting on the sand. Slow, goes where the others are. Brainer on the island, room 116.",
        "brainerz.py, Brainer (Lou), island room 116",
        WATCH, WATCH_FP,
        "~/workspace/imagine_media/media-generation-statue-lou-v3-0-723fc866-0d61-437e-b028-d4b53516be58.webp",
        "small clay figure on a wooden shelf, sitting on sand, field notes beside: FIELD NOTES \u2014 BRAINER LOU \u2014 SLOW, RESTS ON THE SAND, FOLLOWS THE GROUP",
        "alternates v1 `9ef2c75dfb4c6974374b337cf00504fc713eb31933d7ac1613356394b89136fe` and v2 `013923c363c07314cc73f5997ac2c2011ab4e3a8beb46addda2dbd59479043c0`",
    ),
    (
        "The house mouse",
        "House mouse, Mus musculus \u2014 small grey-brown clay mouse, long whiskers, long thin tail, big round ears. Travels along walls, whiskers on the wall, never crosses open space. Nocturnal, gnaws wood and wire, nest of shredded paper in a wall void.",
        "pest_brains.py, mouse brain",
        PEST, None,
        "~/workspace/imagine_media/media-generation-statue-mouse-v1-0-78ce341a-8b0c-49f4-93e2-16141874718d.webp",
        "small clay mouse on a wooden shelf, whiskers touching the wall, long tail trailing, travelling along the wall",
        "one version made, held first try; no alternates",
    ),
    (
        "The house moth",
        "Webbing clothes moth, Tineola bisselliella \u2014 small pale beige clay moth, dusty folded wings, long antennae. Avoids light, prefers dim and dark; the adult does not feed, only the larvae eat wool, silk and fur.",
        "pest_brains.py, moth brain",
        PEST, None,
        "~/workspace/imagine_media/media-generation-statue-moth-v1-0-71e56df8-fc50-4b27-841b-0753f5b94bc5.webp",
        "small clay moth on a wooden shelf in the dark, folded cloth and cobweb beside, dusty folded wings",
        "one version made, held first try; no alternates",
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
    assert len(shelves) == 19, "expected 19 shelves, found %d" % len(shelves)
    assert sha256(WATCH) == WATCH_FP, "watch page fingerprint mismatch"
    entries = []
    for i, (final, idea, lives_in, ref, fp, statue, note, alts) in enumerate(NEW):
        shelf_no = 20 + i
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
        who = final.split(" ")[0]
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
    assert len(check["shelves"]) == 26, "shelf count mismatch after write"
    assert [s["shelf"] for s in check["shelves"]] == list(range(1, 27)), "shelf numbers off"
    with open(BOOK, "a") as f:
        f.write("".join(entries) + "\n")
    print("OK \u2014 shelves 20-26 live, book entries added")
    for s in check["shelves"][19:]:
        print(s["shelf"], "|", s["final"], "| statue fp:", s["statue_fingerprint"][:12])


if __name__ == "__main__":
    main()
