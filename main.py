#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes a single upgraded instant-noodle recipe for ONE pack to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic: the text is a fixed constant, no randomness, no clock,
no network, no input files.
"""

import os
import stat

ENTRY = """Brown-Butter Miso Noodles

Broth: 1 pack chicken noodles + sachet, 500 ml water, 1 tbsp white miso, 1 tbsp butter, 1 tsp chilli crisp, 1 tsp rice vinegar, 1/2 tsp sugar.
Protein: 1 egg, 60 g ham. Veg: 4 spring onions, 30 g sweetcorn. Toppings: 1 tsp sesame seeds, 1/2 lime.

1. Boil 500 ml water on high; add egg, boil 6 1/2 min, cool, peel, halve.
2. Tip out water. Melt butter on medium, 2 min, till amber and nutty; whisk in miso, chilli crisp.
3. Add 500 ml water + sachet; boil, add noodles, cook 3 min.
4. Add ham, sweetcorn, onion whites; cook 1 min. Off heat.
5. Stir in vinegar, sugar and lime juice. Serve in a warm bowl with egg, sesame, onion greens, more chilli crisp.

Variations: (1) Ham -> 80 g fried mushrooms, 1 tsp soy sauce. (2) Lime -> 1 tbsp kimchi brine; top with kimchi.
Tips: (1) Cook noodles 30 sec short of packet time; they finish in broth. (2) Taste before salting: sachet, miso, ham are salty. (3) Serve at once; eat in 5 min, before noodles drink the broth.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
