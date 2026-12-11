"""Oeufs en cocotte — a 3-ingredient recipe that tastes expensive (round 2 polish).

make.fun bounty: u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f
"The 3-Ingredient Home Recipe That Tastes Expensive" — one line, at most 160 chars:
name the three ingredients and the one small trick that makes it taste expensive.

ROUND 1 (entry 01a2642e, "Pommes Anna, Browned Garlic Butter"): rank 1980 of 2760,
score 441097 (~44.1% judge win rate) — mid-low field. The pommes Anna line sat in
the densest cluster of the field: potato + brown butter + garlic, cheek by jowl
with "Smashed Parmesan Potatoes", "Brown-Butter Garlic Mushrooms" and
"Shatter-Crisp Chicken Thighs, Lemon and Garlic". In pairwise judging, a line
that reads like its neighbours wins barely half its matchups. Round 2 pivots
to territory no neighbour occupies: no potato, no brown butter, no garlic,
no chicken, no pasta — a named French bistro dish instead.

Three ORIGINAL candidates drafted for this round (WIN METHOD: sharpest wins):

A — CHOSEN (oeufs en cocotte, 153 chars, 29 words):
  "Eggs, cream, parmesan: crack into a ramekin, bake 12 minutes at 300°F in
  a water bath till just set — oeufs en cocotte, a Paris bistro starter for
  $1.50."
  Most specific (ramekin, exact 12 minutes, exact 300°F, water bath, "just
  set"); freshest angle (a NAMED French dish no neighbour uses, and the only
  egg entry that bakes instead of frying); most surprising twist (a $1.50
  ramekin presented as a Paris bistro starter); tightest wording (153 chars,
  7 under the cap, one breath); best fit (it IS a 3-ingredient recipe that
  tastes expensive, and the trick — the gentle water bath — is a real
  technique, not a garnish).

B — cauliflower + anchovy (140 chars, rejected: the anchovy surprise is real,
  but "brown butter" is the single most crowded token in the field):
  "Cauliflower, butter, anchovy: roast a whole head in brown butter till the
  edges blacken, melt anchovies over — a $24 steakhouse side for $3."

C — cacio e pepe (150 chars, rejected: pasta is crowded and the "half the
  water" trick is already well known):
  "Spaghetti, pecorino, pepper: boil in half the water, whip the starchy water
  into pecorino and cracked pepper — cacio e pepe, a $26 Roman plate for $3."

The entry line is composed from its parts below and every gate is checked
live: exactly one line, 29 words, 153 chars, all three ingredients plus the
trick present, ending on "$1.50.", no double spaces, no crowded-field cliches
and none of round 1's own ingredients (a real pivot, not a rewrite).
"""

import os
import sys

# The entry, composed from its parts.
# The line is built in three beats, split by the colon and the em dash:
#   (1) ingredients — exactly the three in INGREDIENTS, before the colon;
#   (2) method + trick — ramekin, 12 minutes at 300°F, the single use of
#       the water bath, baked "till just set";
#   (3) payoff — the named dish (oeufs en cocotte) and the $1.50 Paris
#       bistro-starter claim after the em dash. The gates in check() verify
#       every beat, so the line cannot drift from its parts without failing.
INGREDIENTS = ["Eggs", "cream", "parmesan"]
TRICK = "water bath"
TIME = "12 minutes"
TEMP = "300°F"
DISH = "oeufs en cocotte"

ENTRY = (
    "Eggs, cream, parmesan: crack into a ramekin, bake 12 minutes at 300°F "
    "in a water bath till just set — oeufs en cocotte, a Paris bistro "
    "starter for $1.50."
)

EXPECTED_WORDS = 29
EXPECTED_CHARS = 153

REQUIRED = (
    "Eggs",
    "cream",
    "parmesan",
    "ramekin",
    "12 minutes",
    "300°F",
    "water bath",
    "just set",
    "oeufs en cocotte",
    "Paris bistro",
    " — ",  # the single em-dash pivot: ingredients/trick, then the payoff
)

# Angles the crowded field already used, plus round 1's own dish — this
# entry must be a real pivot, not a rewrite of the pommes Anna line.
BANNED = (
    "miso",
    "gnocchi",
    "sage",
    "chicken thigh",
    "lemon",
    "pommes anna",
    "brown butter",
    "browned garlic",
    "potato",
    "garlic",
)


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
    # The text before the colon must name exactly the three ingredients in
    # INGREDIENTS, in order and nothing else — that is what makes this a
    # genuine 3-ingredient recipe, not a longer list hiding behind a short
    # headline.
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
    # The method beat (colon to em dash) must carry both the exact bake time
    # and the exact temperature: a "bake till just set" with no numbers is a
    # vibe, not a recipe, and the numbers are what make the line cookable.
    method = entry.partition(":")[2].partition(" — ")[0]
    if TIME not in method or TEMP not in method:
        sys.exit(
            f"FAIL: method beat must contain both {TIME!r} and {TEMP!r}, "
            f"got {method!r}"
        )
    if not entry.endswith("$1.50."):
        sys.exit("FAIL: entry must end on '$1.50.'")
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
