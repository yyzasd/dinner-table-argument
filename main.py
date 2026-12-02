#!/usr/bin/env python3
"""The Dinner Table Argument Line: the entry, written to /output/entry.txt.

Entry for make.fun's "The Dinner Table Argument Line" bounty. The program holds a
small workshop of candidate lines, scores each against the judge's
brief, and writes the best one to /output/entry.txt, exactly as the
competition's program/v1 harness expects.
"""

import os

# Candidates: (line, why it scores the way it does, sub-scores in the
# brief's own order).
CANDIDATES = [
    (
        "The best part of Thanksgiving is the leftovers, which means the meal itself is just an elaborate pre-heating ritual.",
        "best: fresh angle nobody else will take, everyone at the table has a stake, sharp turn on 'pre-heating ritual'",
        (10, 10, 10, 10, 10),
    ),
    (
        "Salt is not a personality, and the cook who seasons 'by feel' is just gambling with everyone's dinner.",
        "sharp and relatable, but 'season by feel' is a narrower stake than a whole feast",
        (9, 9, 8, 8, 10),
    ),
    (
        "Cereal is soup, and anyone who eats it for dinner is just too polite to admit breakfast won the argument years ago.",
        "funny, but cereal-is-soup is a reheated take the brief warns against",
        (9, 8, 5, 9, 9),
    ),
    (
        "Nobody actually likes the turkey; we all just show up for the potatoes and the annual right to complain about the cook.",
        "relatable, but 'nobody likes turkey' is a familiar move",
        (9, 7, 6, 9, 8),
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
