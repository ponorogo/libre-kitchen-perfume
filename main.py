#!/usr/bin/env python3
"""Write the Kitchen Perfumery entry text to the make.fun output directory."""

import os
from pathlib import Path

ENTRY = """Libre at the Kitchen Table: Lavender-Orange Blossom Perfume

An original, beginner-friendly take on Libre's public notes — not its
proprietary formula. Makes 30.0 g: bright lavender, citrus, white flowers,
warm musk. Weigh on a 0.01 g scale; grams beat drops.

INGREDIENTS (30.0 g total; all cosmetic-grade, accords pre-diluted)
- 25.5 g perfumer's alcohol (ethanol)
Top: 0.6 g lavender oil, 0.5 g mandarin oil, 0.2 g blackcurrant bud accord,
0.3 g petitgrain oil
Heart: 0.5 g lavender absolute/accord, 0.6 g orange blossom/neroli accord,
0.4 g jasmine accord
Base: 0.6 g white musk fragrance oil, 0.4 g vanilla accord/vanillin solution,
0.3 g cedarwood oil, 0.1 g ambergris accord/ambroxan solution
Fragrance 4.5 g + alcohol 25.5 g = 30.0 g.

METHOD

1. Tare a clean, dry glass beaker on the scale.
2. Weigh in base notes, then heart, then top, taring between additions so
   each gram amount stays exact.
3. Add the 25.5 g alcohol slowly down the side; stir gently with a clean
   glass rod 1 minute, until clear.
4. Funnel into a clean, dark 30 ml spray bottle; cap tightly, label with
   name and date.
5. Macerate 14 days in a cool, dark cupboard, away from heat/sunlight.
   Shake gently daily for 7 days, then leave undisturbed: the alcohol edge
   softens as lavender melts into orange blossom.
6. Rest 2 more days unshaken. If cloudy, filter once through an unbleached
   coffee filter. Spray: lavender-citrus over musky vanilla.

SAFETY — PATCH TEST FIRST
Follow each supplier's usage limits. Spray inner elbow, wait 24 hours; skip
if redness/itching. Keep from eyes, broken skin, children, open flame
(flammable).
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
