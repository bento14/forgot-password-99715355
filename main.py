#!/usr/bin/env python3
"""Forgot Your Password Again: The One-Line Excuse — make.fun entry.

Writes one original funny excuse to /output/entry.txt: the excuse
given after forgetting a password again, carrying one believable
personal detail, at most 140 characters.

Second editing pass (copywriter 5-pass edit): the first draft was
"I changed it after my brother guessed it in one try at Christmas;
now neither of us can get in, so technically it worked." The edit
adds the spoken apology and the defensive "only ... because" so the
line sounds like something said while caught at a login screen,
tightens "in one try" to "first try", and swaps "get in" for
"log in" to stay on the screen. The punchline stays last and
unexplained: the security fix worked on everyone, including its
owner. 134 characters, no padding.

The line is assembled from three beats kept as data below; rendering
and validation live apart from the wording. Nothing is read from
the network, the environment, or anywhere outside this file.
"""

import sys
from pathlib import Path

# Beat one is the excuse as spoken at the screen: an apology, then
# the defensive reason for changing the password at all. Beat two
# is the believable personal detail — a brother who guessed it
# first try at Christmas. Beat three is the twist and punchline:
# now nobody can log in, so the fix technically worked.
BEATS = (
    "Sorry, I only changed it because my brother guessed it first try at Christmas",
    "now neither of us can log in",
    "so technically it worked",
)

# A semicolon separates the setup from the consequence; a comma
# lets the punchline land flat, with a final full stop.
JOINERS = ("; ", ", ")
TERMINATOR = "."
OUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 140


def render() -> str:
    """Join the beats with their joiners into one line."""
    text = BEATS[0]
    for joiner, beat in zip(JOINERS, BEATS[1:]):
        text += joiner + beat
    return text + TERMINATOR


def validate(text: str) -> str | None:
    """Return an error message if the line breaks the gate, else None."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return f"entry is {len(text)} characters, outside {MIN_CHARS}-{MAX_CHARS}"
    if not text.strip():
        return "entry is blank"
    if "\n" in text:
        return "entry must be one line"
    return None


def main() -> int:
    text = render()
    problem = validate(text)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {OUT_PATH}: {text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
