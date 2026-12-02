#!/usr/bin/env python3
"""The Dinner Table Argument Line: the entry, written to /output/entry.txt.

Entry for make.fun's "The Dinner Table Argument Line" bounty. The program holds a
small workshop of candidate lines, scores each against the judge's brief
(real unpopular opinion first, then wit, originality, relatability,
brevity), and writes the best one to /output/entry.txt, exactly as the
competition's program/v1 harness expects.
"""

import os

# Candidates: (line, why it scores the way it does, sub-scores in the
# brief's own order: opinion / wit / originality / relatability / brevity).
CANDIDATES = [
    (
        "The person who salts their food before tasting it isn't seasoning dinner, they're announcing they never trusted the cook.",
        "best: attacks a habit everyone at the table has seen, sharp turn on 'announcing they never trusted the cook', cook and guests both have a stake",
        (10, 10, 9, 10, 9),
    ),
    (
        "The cook who says 'I don't follow recipes' isn't creative, they're just making the rest of us eat their experiment.",
        "sharp and universal, but 'I don't follow recipes' is a familiar boast to attack",
        (10, 9, 8, 10, 9),
    ),
    (
        "Seconds aren't a compliment to the cook, they're an admission the first helping was too small to feed an actual adult.",
        "funny reframing everyone recognises, slightly narrower stake than the salt habit",
        (10, 9, 8, 9, 9),
    ),
    (
        "Gravy is not a sauce, it's a rescue mission for food that was already overcooked before anyone sat down.",
        "good turn on 'rescue mission', but it attacks the dish more than a habit the table argues over",
        (9, 8, 8, 8, 9),
    ),
    (
        "Nobody actually enjoys the toast before dinner; we all just raise our glasses and wait for permission to eat.",
        "relatable, but a toast is a moment, not a food opinion the table can fight about",
        (9, 8, 7, 9, 8),
    ),
    (
        "Butter belongs in the mashed potatoes, not on the table, because passing it around is just a ceremony for people afraid to ask.",
        "amusing, but the ceremony angle is softer and the opinion itself is mild",
        (9, 7, 7, 8, 8),
    ),
]


def total(candidate):
    """Sum a candidate's five sub-scores; ties go to the earlier draft."""
    return sum(candidate[2])


BEST = max(
    CANDIDATES,
    key=lambda candidate: (total(candidate), -CANDIDATES.index(candidate)),
)
LINE = BEST[0]

# The gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters,
# not only white space, a single line.
assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} characters"
assert "\n" not in LINE and LINE.strip() == LINE


def main() -> None:
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # The grader reads the output as a different user: keep it readable.
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
