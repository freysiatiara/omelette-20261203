"""Omelette-recipe entry for make.fun: One Pan, One Perfect Omelette.

Writes one complete omelette recipe as plain text to entry.txt in the
grader's output directory. Stdlib only, no network, deterministic.
"""

import os

# The winning recipe from the pairwise tournament (see CANDIDATES.md):
# the 90-second French omelette. 933 characters, under the 1000 cap.
# Exact amounts, times and heat; two variations; three tips.
ENTRY = (
    "The 90-Second French Omelette\n"
    "3 large eggs (150g), 15g cold butter, 1 tbsp cold water, pinch salt, "
    "20g grated Gruyere, 1 tbsp chives.\n"
    "Whisk eggs, water, salt 30 sec until uniform. Melt 10g butter in a "
    "20cm nonstick pan on medium-low until foaming, about 30 sec, never "
    "browning. Pour in eggs; stir with a fork 20 sec, scraping edges, "
    "until softly thickened like custard. Stop stirring, tilt and shake "
    "10 sec to level. Scatter cheese and chives on the near half, fold "
    "the far half over, slide onto a warm plate, rest 30 sec: carryover "
    "heat finishes it glossy, never rubbery.\n"
    "Variations: (1) Cacio e pepe: swap Gruyere for 20g pecorino plus "
    "cracked black pepper. (2) Miso mushroom: saute 40g sliced mushrooms "
    "in butter 2 min, stir in 1 tsp white miso.\n"
    "Tips: (1) Cold water makes steam, and steam puffs the eggs. "
    "(2) Pull it off the heat while it still looks underdone. "
    "(3) Warm the plate first: a cold plate shocks a hot omelette stiff."
)


def output_dir():
    """Resolve the output directory the way the grader provides it."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main():
    # Revision guard (added after the first draft): the gate requires
    # 1-1000 chars of non-whitespace UTF-8 text. Refuse to write anything
    # else rather than emit a broken entry.
    text = ENTRY
    if not text or not text.strip():
        raise SystemExit("entry is empty")
    if len(text) > 1000:
        raise SystemExit("entry exceeds the 1000-character gate")
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Plain open/write leaves mode 0600 under some umasks and the grader
    # (uid 65534, read-only fs) cannot read that; force world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
