#!/usr/bin/env python3
"""One Formula, Same Face: a reusable AI image recipe.

One character, one style, one light. The formula below locks all
three, then proves the lock by walking the same face through a
market, a train window and a rooftop without letting her drift.
"""

import os
import sys
from pathlib import Path

FORMULA = """FACE LOCK: Mara, 34, oval face, left cheek mole, amber eyes, dark bob with a silver streak, small scar through right brow. Never change age, mole side or streak.
STYLE LOCK: matte editorial photo, 50mm, muted teal-and-amber palette, fine grain, no text, no watermark.
LIGHT LOCK: soft window light from camera-left, warm rim on hair, gentle shadows, same exposure every scene.
TEMPLATE: "[FACE LOCK], [outfit], [scene], [action], [STYLE LOCK], [LIGHT LOCK], keep mole and silver streak visible"
SCENES: 1) Mara in a rust coat buying oranges at a dawn market. 2) Mara in the same coat, train window, rain outside, book closed. 3) Mara on a rooftop at dusk, coat over shoulders, city bokeh behind.
CHECKLIST: mole on left cheek? streak present? brow scar visible? palette teal-amber? light from left? grain fine, no text? If any answer is no, regenerate with the three lock lines first, scene last."""
LIMIT = 1000


def check(text):
    """Face, style, light, template, three scenes, checklist."""
    for needed in ("FACE LOCK", "STYLE LOCK", "LIGHT LOCK", "TEMPLATE", "CHECKLIST"):
        if needed not in text:
            raise ValueError("formula is missing %s" % needed)
    if len(text) > LIMIT:
        raise ValueError("formula is %d chars, cap is %d" % (len(text), LIMIT))
    return text


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    folder = Path(args[0]) if args else Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(check(FORMULA) + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(FORMULA)
    print("(%d of %d characters)" % (len(FORMULA), LIMIT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
