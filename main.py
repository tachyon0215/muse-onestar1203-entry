#!/usr/bin/env python3
"""Emit a visiting alien's one-star review of Earth.

The whole submission is one fixed verdict. This script keeps the
review as separate grievances, stitches them together, sanity-checks
the result, and drops it into the output folder as entry.txt.
Same bytes on every run: no input, no clock, no dice.
"""

import os

# The review, broken into the pieces a booking site would display.
RATING = "One star"
GRIEVANCES = (
    "my 'fast' train never arrived",
    "my paid window seat faced a wall",
    "and the water cost extra",
)
SIGN_OFF = "Would not orbit again."
LIMIT = 250  # the sprint caps the verdict at 250 characters


def compose_review() -> str:
    """Assemble the final line from its segments, in display order."""
    segments = [RATING + ":", ", ".join(GRIEVANCES) + ".", SIGN_OFF]
    return " ".join(segments)


def check_review(body: str) -> None:
    """Refuse to write anything that breaks the sprint's shape."""
    problems = []
    if not body.strip():
        problems.append("the review is blank")
    if len(body) > LIMIT:
        problems.append("the review is over the character limit")
    if "\n" in body or "\r" in body:
        problems.append("the review spills onto a second line")
    if sum(body.count(mark) for mark in ".!?") > 2:
        problems.append("the review rambles past two sentences")
    if problems:
        raise SystemExit("entry rejected: " + "; ".join(problems))


def target_path() -> str:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def run() -> None:
    body = compose_review()
    check_review(body)
    with open(target_path(), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(body + "\n")


if __name__ == "__main__":
    run()
