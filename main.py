#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

Writes the frozen miso-peanut noodle recipe (978 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output. Standard library
only, fully deterministic: a fixed string, no clock, no randomness, no
network — every run writes the same bytes and never touches any other
file in the output directory.
"""

import os

RECIPE = """MISO-PEANUT NOODLE BOWL
1 pack instant noodles, 500ml water, 1 tbsp white miso, 1 tbsp peanut butter, 1 tsp chilli crisp, 1 tsp rice vinegar, 100g Spam diced, 1 egg, 80g bok choy, 2 spring onions, 1 tsp sesame seeds.
1. Fry Spam in a dry pot on medium-high 3 min until crisp, set aside.
2. Boil 500ml water in the same pot on high, add egg, cook 6.5 min, lift out, cool in cold water, peel, halve.
3. Boil noodles in the same water 2 min 30 sec on medium, stir in half the sachet, miso, peanut butter, chilli crisp, taste before adding the rest; miso and Spam are salty.
4. Add bok choy, cook 1 min until wilted. Off heat, stir in vinegar.
5. Bowl noodles, ladle broth, top egg, Spam, spring onions, sesame.
Variations: Swap Spam for 100g firm tofu, fried 4 min. Swap bok choy for 80g frozen peas, add last 1 min.
Tips: Whisk miso and peanut butter in 3 tbsp broth, no lumps. Hold vinegar until off heat, keeps broth bright. Pull noodles 30 sec early - they finish in hot broth."""


def _output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    text = RECIPE
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"recipe is {len(text)} chars, outside the 1-1000 gate")
    if not text.strip():
        raise SystemExit("recipe is blank")
    if not text.isascii():
        raise SystemExit("recipe must be ASCII")
    out_dir = _output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
