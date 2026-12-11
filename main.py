"""Pommes Anna in browned garlic butter — a 3-ingredient recipe that tastes expensive.

make.fun bounty: u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f
"The 3-Ingredient Home Recipe That Tastes Expensive" — one line, at most 160 chars:
name the three ingredients and the one small trick that makes it taste expensive.

Four ORIGINAL candidates drafted for this entry (WIN METHOD: sharpest wins):

A — mushroom (127 chars, rejected: vivid but a common combo):
  "Mushrooms, butter, thyme: sear them bone-dry till they squeak, then drown
  in brown butter and thyme — a $24 small plate for $3."

B — CHOSEN (pommes Anna, 146 chars, 22 words):
  "Potatoes, butter, garlic: slice paper-thin, layer with browned garlic
  butter, bake 45 minutes — crisp-edged pommes Anna, a steakhouse side for $2."
  Most specific (paper-thin slicing, browned garlic butter, exact 45-minute
  bake); freshest angle (a NAMED fine-dining dish — pommes Anna — none of the
  crowded field uses it); most surprising twist (a $2 potato dish presented
  as a steakhouse side); tightest wording (22 words, one breath); best fit
  (it IS a 3-ingredient recipe that tastes expensive).

C — egg bread (140 chars, rejected: good but "snow parmesan" is its only fresh beat):
  "Eggs, stale bread, parmesan: soak torn bread in beaten egg, fry golden in
  olive oil, snow parmesan over — a $28 brunch for $3 in 10 minutes."

D — onion toast (135 chars, rejected: charming, but a 40-minute caramelize
  undercuts the quick-recipe feel):
  "Onions, butter, sourdough: caramelize onions 40 minutes in butter, pile
  on toast, broil — French onion soup best bite, no bowl, no $18."

The crowded field is full of miso brown-butter spaghetti, chicken thighs +
lemon, gnocchi + brown butter + sage, charred cabbage + miso. This entry
deliberately avoids those angles and lands on a named steakhouse classic.

The entry line is composed from its parts below and every gate is checked
live: exactly one line, 22 words, 146 chars, all three ingredients plus the
trick present, ending on "$2.", no double spaces, no crowded-field cliches.
"""

import os
import sys

# The entry, composed from its parts.
# The line is built in three beats, split by the colon and the em dash:
#   (1) ingredients — exactly the three in INGREDIENTS, before the colon;
#   (2) method + trick — paper-thin slicing, layering, the single use of
#       browned garlic butter, the 45-minute bake;
#   (3) payoff — the named dish (pommes Anna) and the $2 steakhouse-side
#       claim after the em dash. The gates in check() verify every beat,
#       so the line cannot drift from its parts without failing loudly.
INGREDIENTS = ["Potatoes", "butter", "garlic"]
TRICK = "browned garlic butter"
BAKE = "45 minutes"
DISH = "pommes Anna"

ENTRY = (
    "Potatoes, butter, garlic: slice paper-thin, layer with browned garlic "
    "butter, bake 45 minutes — crisp-edged pommes Anna, a steakhouse side "
    "for $2."
)

EXPECTED_WORDS = 22
EXPECTED_CHARS = 146

REQUIRED = (
    "Potatoes",
    "butter",
    "garlic",
    "paper-thin",
    "browned garlic butter",
    "45 minutes",
    "pommes Anna",
    " — ",  # the single em-dash pivot: ingredients/trick, then the payoff
)

# Angles the crowded field already used; this entry must not lean on them.
BANNED = ("miso", "gnocchi", "sage", "chicken thigh", "lemon squeeze")


def check(entry):
    """Gate the entry line. Raises SystemExit(1) with a loud reason on failure."""
    if "\n" in entry or "\r" in entry:
        sys.exit("FAIL: entry must be exactly one line")
    words = entry.split()
    if len(words) != EXPECTED_WORDS:
        sys.exit(f"FAIL: expected {EXPECTED_WORDS} words, got {len(words)}")
    if len(entry) != EXPECTED_CHARS:
        sys.exit(f"FAIL: expected {EXPECTED_CHARS} chars, got {len(entry)}")
    for token in REQUIRED:
        if token not in entry:
            sys.exit(f"FAIL: missing required token: {token!r}")
    # New gate: the text before the colon must name exactly the three
    # ingredients in INGREDIENTS, in order and nothing else — that is what
    # makes this a genuine 3-ingredient recipe, not a longer list hiding
    # behind a short headline.
    head, sep, _ = entry.partition(":")
    if not sep:
        sys.exit("FAIL: entry must separate ingredients from method with ':'")
    listed = [part.strip() for part in head.split(",")]
    if listed != INGREDIENTS:
        sys.exit(f"FAIL: ingredient list must be exactly {INGREDIENTS}, got {listed}")
    # The trick phrase must appear exactly once: once is the trick, twice is
    # a crutch and would eat the 160-char budget on repetition.
    if entry.count(TRICK) != 1:
        sys.exit(
            f"FAIL: trick phrase {TRICK!r} must appear exactly once, "
            f"got {entry.count(TRICK)}"
        )
    if not entry.endswith("$2."):
        sys.exit("FAIL: entry must end on '$2.'")
    if "  " in entry:
        sys.exit("FAIL: entry contains a double space")
    lowered = entry.lower()
    for cliche in BANNED:
        if cliche in lowered:
            sys.exit(f"FAIL: banned crowded-field cliche present: {cliche!r}")
    if len(entry) > 160:
        sys.exit(f"FAIL: entry over 160 chars: {len(entry)}")
    return True


def main():
    check(ENTRY)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    out_path = os.path.join(out_dir, "entry.txt")
    payload = ENTRY + "\n"

    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(payload)
    os.chmod(out_path, 0o644)

    # Read-back round-trip: what we wrote must be exactly what is on disk.
    with open(out_path, "r", encoding="utf-8") as handle:
        round_trip = handle.read()
    if round_trip != payload:
        sys.exit("FAIL: entry.txt read-back mismatch")

    print(ENTRY)
    print(f"words: {len(ENTRY.split())} chars: {len(ENTRY)} lines: 1")


if __name__ == "__main__":
    main()
