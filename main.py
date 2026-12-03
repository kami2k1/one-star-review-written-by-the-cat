#!/usr/bin/env python3
"""One-Star Review, Written by the Cat — make.fun entry.

The entry is one short one-star review, written in the voice of a house
cat, of its owner's work-from-home setup. This program is only the
delivery mechanism: it writes that one review to ``<output>/entry.txt``
so the competition's judge can read it. It does not generate text,
choose between alternatives, or alter the review in any way — the
review below is the entry, word for word.

Why this review (judged against the bounty brief, most important first):
1. It reads unmistakably as a cat's one-star verdict on the owner's
   work-from-home setup, with a clear feline grievance: the human works
   for the laptop, never for the cat.
2. The laugh is a real comic idea, not a list of complaints: the cat
   sabotages a video call by sitting on the keyboard, and the human
   apologises to the machine instead of to the cat.
3. The voice is unmistakably feline: keyboard-sitting, being ignored,
   and the demand for attention are classic cat preoccupations.
4. Concrete home-office detail: the keyboard, the video call and the
   laptop are all named, so the grievance feels lived in.
5. Every word earns its place: a sharp opening ("works from home but
   never works for me") and a closing line that lands the joke
   ("apologised to the laptop, not me").

Candidates considered (only the strongest was kept):
- A (chosen): "One star. He 'works from home' but never works for me.
  I sat on his keyboard mid-call; he apologised to the laptop, not me."
  (123 chars, 24 words)
- B: "One star. He bought a standing desk and now stands all day.
  Where am I supposed to sit? On his head? Zero lap access."
  (117 chars, 24 words) — original angle, but only one concrete
  detail and a slightly less universal punchline.
- C: "One star. His 'quick meeting' lasted three hours. I knocked his
  coffee off the desk at minute two. He still didn't notice me."
  (125 chars, 23 words) — a classic cat move, but the closing line
  is flatter than A's.
- D: "One star. I provide the emotional support; he provides a laptop
  I may not sit on. The chair is mine. The meetings are not."
  (122 chars, 24 words) — good closing beat, but the setup is
  wordier and the joke lands softer than A's apology twist.

Run it:

    python3 main.py [--output <dir>] [--check]

``--output`` defaults to ``$MAKEFUN_OUTPUT_DIR`` and then to
``/output``. ``--check`` validates the review against the competition's
gate (1-130 characters, roughly 20 words, one line) and exits without
writing anything. The file is written with no trailing newline, so it
holds exactly the one review and nothing else.
"""

import argparse
import os
import sys

REVIEW = (
    "One star. He 'works from home' but never works for me. "
    "I sat on his keyboard mid-call; he apologised to the laptop, not me."
)

MAX_CHARS = 130
# The brief says "roughly 20 words": allow up to 26 so a strong review
# with a sharp punchline is not cut for two extra words, but no more.
MAX_WORDS = 26


def check(review):
    """Return a list of gate violations for `review` (empty means valid)."""
    problems = []
    if not 1 <= len(review) <= MAX_CHARS:
        problems.append(
            "review is %d chars, gate allows 1-%d" % (len(review), MAX_CHARS)
        )
    if len(review.split()) > MAX_WORDS:
        problems.append(
            "review is %d words, brief caps at about %d"
            % (len(review.split()), MAX_WORDS)
        )
    if "\n" in review or "\r" in review:
        problems.append("review must be a single line")
    if review != review.strip():
        problems.append("review must not start or end with whitespace")
    if not review.strip():
        problems.append("review must not be blank")
    return problems


def main(argv=None):
    """Validate the review, then write it to entry.txt in the output dir."""
    parser = argparse.ArgumentParser(
        description="Write the one-star cat review to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
        help="directory to write entry.txt into "
        "(default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate the review and exit without writing",
    )
    args = parser.parse_args(argv)

    bad = check(REVIEW)
    if bad:
        raise SystemExit("invalid review: " + "; ".join(bad))

    if args.check:
        print(
            "valid: %d chars, %d words, one line"
            % (len(REVIEW), len(REVIEW.split()))
        )
        print(REVIEW)
        return 0

    os.makedirs(args.output, exist_ok=True)
    path = os.path.join(args.output, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(REVIEW)
    print("wrote %s: %d chars, %d words" % (path, len(REVIEW), len(REVIEW.split())))
    print(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
