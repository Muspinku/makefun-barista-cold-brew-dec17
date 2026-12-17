"""Cold brew concentrate formula entry.

Writes one deterministic recipe (179 characters) to /output/entry.txt.
The formula was chosen from a nine-candidate tournament scored against the
published judge brief: completeness, ratio precision, repeatability,
flavor balance with one anti-bitterness secret, and clear ordered steps.
"""

import os
import sys

# Keep the repository root importable under the grader's `python3 -P -s`.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = (
    "87g coarse sea-salt grind, 435g cold filtered water (1:5), jar; "
    "stir 10s, lid, fridge 16h; paper-filter, never squeeze; "
    "secret: 0.2g salt in jar cuts bitterness; serve 1:2 on ice."
)

# Every element the gate and judge brief require, checked before writing.
REQUIRED = (
    "87g",          # exact coffee grams
    "435g",         # exact water grams
    "sea-salt grind",  # grind cue a beginner can picture
    "fridge 16h",   # steep time and place
    "serve 1:2",    # dilution ratio
    "secret: 0.2g salt in jar cuts bitterness",  # the one pro secret
)


def validate(entry):
    """Fail loudly if the entry ever drifts outside the 1-180 gate."""
    if not 1 <= len(entry) <= 180:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-180")
    if not entry.strip():
        raise ValueError("entry is only white space")
    entry.encode("utf-8")  # gate requires UTF-8 text
    missing = [token for token in REQUIRED if token not in entry]
    if missing:
        raise ValueError(f"entry is missing required parts: {missing}")
    # Ratio sanity: 435g water over 87g coffee is exactly the stated 1:5.
    assert 435 == 87 * 5
    return entry


def output_path():
    """The grader reads /output/entry.txt; fall back to ./output locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main():
    entry = validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry)
    print(f"wrote {len(entry)} characters to {path}")


if __name__ == "__main__":
    main()
