#!/usr/bin/env python3
"""Good Girl at the Kitchen Bench.

Writes a beginner inspired-by perfume recipe (at most 1,000
characters) using only the public Good Girl notes to
/output/entry.txt.
"""

import os

TEXT = """Good Girl, inspired — kitchen-bench version (~30 g, ~15% oils)

Weigh into a clean glass bottle (0.01 g scale):
- Tuberose absolute 1.05 g
- Jasmine sambac absolute 0.85 g
- Coffee absolute 0.50 g
- Cacao absolute 0.30 g
- Almond (bitter almond, diluted) 0.20 g
- Tonka bean absolute 0.65 g
- Vanilla absolute 0.95 g
- Perfumer's alcohol (ethanol) 25.5 g

Mix: add the absolutes first, swirl until blended, then add the alcohol slowly and swirl again — never shake hard. Cap and label with the date. Macerate 4 weeks in a cool, dark cupboard, swirling daily for the first week; coffee and almond soften as tuberose and jasmine bloom over the tonka, cacao and vanilla base. Rest 2 days, then decant into a spray bottle, leaving sediment behind.

Safety: patch-test first — one spray on the inner elbow, wait 24 hours, stop if it itches or reddens. Keep from eyes, broken skin, children and flames; alcohol is flammable. Public notes only, not the original formula."""


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
