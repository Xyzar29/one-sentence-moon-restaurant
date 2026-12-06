#!/usr/bin/env python3
"""One-sentence Moon restaurant review.

Writes a single-sentence review of the Moon as a restaurant to
``<output>/entry.txt`` (``$MAKEFUN_OUTPUT_DIR`` when set, else ``/output``).

The review is one sentence of at most 240 characters: a verdict, the room,
the service, the dish and the bill, with the punchline landing on the last
beat. Pure standard library.
"""

import os

REVIEW = (
    "Three stars for the Moon's only restaurant: freeze-dried duck in a grey "
    "dust-bowl room beneath an Earthrise no table on Earth can match, a waiter "
    "floating past once an hour, and a bill that charges you for the gravity "
    "you didn't use."
)


def main() -> None:
    # The gate accepts 1-240 characters; refuse to write an entry that
    # would fail it instead of silently submitting an invalid one.
    if not 1 <= len(REVIEW) <= 240:
        raise ValueError(
            f"review is {len(REVIEW)} characters, outside the 1-240 gate"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
