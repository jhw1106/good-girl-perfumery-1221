#!/usr/bin/env python3
"""Good Girl at the Kitchen Bench.

Writes a beginner inspired-by perfume recipe (at most 1,000
characters) built only from the public Good Girl notes, with grams,
mixing and maceration steps, curing time and patch-test safety,
to /output/entry.txt.
"""

import os

TEXT = """Good Girl, inspired — made at the kitchen bench (~30 g, ~15% oils)

On a 0.01 g scale, weigh into a clean glass bottle:
- Tuberose absolute 1.05 g
- Jasmine sambac absolute 0.85 g
- Coffee absolute 0.50 g
- Cacao absolute 0.30 g
- Almond, bitter and diluted, 0.20 g
- Tonka bean absolute 0.65 g
- Vanilla absolute 0.95 g
- Perfumer's alcohol (ethanol) 25.5 g

Method: swirl the absolutes together first until they marry, then pour in the alcohol slowly and swirl again; never shake hard. Cap, label with today's date, and macerate 4 weeks in a cool dark cupboard, swirling daily through week one. The coffee-almond opening softens while tuberose and jasmine bloom over a tonka, cacao and vanilla base. Rest 2 days, then decant to a spray bottle, leaving sediment behind.

Safety: patch-test before wearing — one spray inside the elbow, wait 24 hours, and stop if it itches or reddens. Keep away from eyes, broken skin, children and flames; alcohol burns. Public notes only, not the original formula."""


def main():
    # Gate: 1 to 1,000 characters.
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
