"""One Pack, One Seriously Upgraded Bowl — entry writer.

Writes the exact recipe text to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output). Deterministic: fixed string, no network, no clock,
no randomness, no file reads.
"""

# Verified: entry.txt is 978 chars (SHA256 c6a67cb2...46c1), gate 1-1000.
import os

RECIPE = (
    "MISO-PEANUT NOODLE BOWL\n"
    "1 pack instant noodles, 500ml water, 1 tbsp white miso, 1 tbsp peanut "
    "butter, 1 tsp chilli crisp, 1 tsp rice vinegar, 100g Spam diced, "
    "1 egg, 80g bok choy, 2 spring onions, 1 tsp sesame seeds.\n"
    "1. Fry Spam in a dry pot on medium-high 3 min until crisp, set aside.\n"
    "2. Boil 500ml water in the same pot on high, add egg, cook 6.5 min, lift out, "
    "cool in cold water, peel, halve.\n"
    "3. Boil noodles in the same water 2 min 30 sec on medium, stir in half the sachet, "
    "miso, peanut butter, chilli crisp, taste before adding the rest; miso and "
    "Spam are salty.\n"
    "4. Add bok choy, cook 1 min until wilted. Off heat, stir in vinegar.\n"
    "5. Bowl noodles, ladle broth, top egg, Spam, spring onions, sesame.\n"
    "Variations: Swap Spam for 100g firm tofu, fried 4 min. Swap bok choy for 80g "
    "frozen peas, add last 1 min.\n"
    "Tips: Whisk miso and peanut butter in 3 tbsp broth, no lumps. Hold "
    "vinegar until off heat, keeps broth bright. Pull noodles 30 sec early - "
    "they finish in hot broth."
)


def main() -> None:
    if not 1 <= len(RECIPE) <= 1000 or not RECIPE.strip():
        raise ValueError("recipe must be 1-1000 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
