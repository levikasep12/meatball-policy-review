#!/usr/bin/env python3
"""Writes one Yelp-style review of living with my human, from the dog's side
of the lease, to /output/entry.txt.

The review is assembled from a fixed household profile: the rating, the
standing complaint, and the one policy that keeps this dog renewing.
Deterministic: every run writes the same bytes.
"""

import os

MAX_CHARS = 199

# One household, seen from the floor up.
HOUSEHOLD = {
    "rating": "★★★★☆",
    # The thing this dog keeps coming back for, pinned to one exact habit.
    "redeeming_detail": (
        "he eats standing at the open fridge at 2 a.m. "
        "and always drops exactly one meatball"
    ),
    # The standing complaint, in reviewer language.
    "complaint": "management ignores my 6 a.m. complaints",
    # The verdict a loyal, repeat customer reaches.
    "verdict": "but the meatball policy keeps me here",
}


def build_review(household):
    review = (
        f"{household['rating']} Would renew: {household['redeeming_detail']}. "
        f"{household['complaint'].capitalize()}, {household['verdict']}."
    )
    if len(review) > MAX_CHARS:
        raise ValueError(f"review is {len(review)} chars, over the {MAX_CHARS} cap")
    if not review.strip():
        raise ValueError("review is empty")
    return review


def main():
    review = build_review(HOUSEHOLD)
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(review + "\n")


if __name__ == "__main__":
    main()
