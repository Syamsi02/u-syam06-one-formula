"""One Formula, Same Face: a reusable AI image recipe.

Locks three things at once -- one named face, one style, one light --
then proves the lock by writing the same character into three scenes.
"""

import os

FORMULA = """SAME FACE FORMULA - copy locks verbatim, change only slots.
FACE LOCK: Mara Voss, 34, olive skin, dark bob, silver streak left, green eyes, scar through right eyebrow, gap between front teeth. Hair, scar, teeth never change.
STYLE LOCK: 35mm film photo, teal-and-amber grade, soft grain, no beauty filter, no CGI gloss.
LIGHT LOCK: one warm light from frame-left, deep soft shadows, catchlight in both eyes.
TEMPLATE: "Mara Voss, 34, olive skin, dark bob, silver streak left, green eyes, scar through right eyebrow, gap teeth, [OUTFIT], [ACTION], [PLACE], 35mm film photo, teal-amber grade, warm light left --ar 4:5 --seed 4417"
SAME MARA, THREE SCENES: 1) yellow raincoat, laughing at a night-market stall, steam lit amber. 2) grey suit, presenting in a boardroom, window light left. 3) overalls, fixing a bicycle at dawn, porch light left.
CHECKLIST: scar right brow? streak left? gap teeth? light from left? teal shadows, amber highlights? Two fails: regenerate seed+1, never edit the face block."""


def main() -> None:
    assert FORMULA.strip()
    assert 1 <= len(FORMULA) <= 1000, len(FORMULA)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(FORMULA)


if __name__ == "__main__":
    main()
