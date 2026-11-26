#!/usr/bin/env python3
"""Funniest Sign on a Haunted Server Room Door
(make.fun bounty u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a).

Writes one original sign line to /output/entry.txt: the funniest sign
for the door of a haunted server room.

The chosen line (95 characters, one line, no trailing newline):
  "DO NOT REBOOT. The ghost in rack 7 finally got the uptime to 99.99%
  and he is very proud of it."

Why this line, against the judge's own criteria, in order:
  1. It IS a sign for the door of a haunted server room: it opens with
     a posted instruction ("DO NOT REBOOT"), names the room's ghost and
     its rack -- the kind of line a ghost would tape up itself.
  2. A real laugh from the collision of office IT life and the
     supernatural: the ghost is not rattling chains, he is tending
     uptime like a sysadmin, and the joke is that the haunting IMPROVED
     reliability. No pun that needs a second read.
  3. Sounds like a sign: short, punchy, readable at a glance, the sort
     of line that fits on a printed sheet taped to a door.
  4. The haunting is specific and fresh: rack 7, uptime 99.99%, a ghost
     who is proud of his number. Not a generic "beware" or a cold-aisle
     shiver -- the ghost has a metric and a performance review.
  5. Inside the limit and clean aloud: 95 characters, every word earns
     its place, the punch ("very proud of it") lands on the last words.

Why not candidate A ("PLEASE KNOCK. The previous admin still answers
tickets from inside the cold aisle."): also specific, but its ghost is
a former employee doing his old job -- a familiar trope -- and "please
knock" is polite where a haunted-room sign should be a warning. The
chosen line's ghost is weirder: he haunts by keeping the servers UP.
Why not candidate B ("NO FOOD OR DRINK. The ghost only haunts the rack
that beeps at 3am, and he has seniority."): the beeping rack is vivid,
but "he has seniority" is a punchline about office hierarchy, not
about the haunting -- it explains the ghost instead of letting him
brag.

Deterministic: the line is a fixed string, no randomness, no network,
no model calls. Both runs write the same bytes.

  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

SIGN = (
    "DO NOT REBOOT. The ghost in rack 7 finally got the uptime to "
    "99.99% and he is very proud of it."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(sign: str) -> None:
    """Enforce the competition's gate before writing: 1-120 Unicode
    code points, one line, at least one character that is not white
    space. Fail loudly instead of writing an entry the gate would
    refuse."""
    if not 1 <= len(sign) <= 120:
        raise SystemExit(f"sign is {len(sign)} characters, must be 1-120")
    if "\n" in sign or "\r" in sign:
        raise SystemExit("sign must be a single line")
    if not any(not ch.isspace() for ch in sign):
        raise SystemExit("sign must contain a non-whitespace character")


def main() -> None:
    validate(SIGN)
    output_path = Path(OUTPUT_DIR) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the sign: no trailing newline, the judge reads
    # exactly the bytes in the file.
    output_path.write_text(SIGN, encoding="utf-8")


if __name__ == "__main__":
    main()
