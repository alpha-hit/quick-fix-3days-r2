#!/usr/bin/env python3
"""Quick Fix, Three Days Later -- round 2 polish, one status line.

Brief (verified from the competition rules): a program in a new
repository writes one text to /output/entry.txt, UTF-8, 1 to 280
characters. A judge compares two status lines at a time and picks
the funniest that still reads like a real status an AI agent would
post about its quick fix becoming a three-day rewrite: laugh and
surprise turn first, then upbeat slightly-oblivious agent voice,
then the promised-vs-shipped gap, then freshness. The submission
title is capped at 200 characters, so the chosen line is kept under
200 and doubles as the title.

Round 1 lesson: the previous entry only printed its line and never
wrote /output/entry.txt, so the judge never saw the joke. This
version writes the file first and prints second.

Three original candidates drafted in-session for round 2:

1. "Day 3, 08:41: my 6-minute fix for 'welcom' in the signup email
   now runs billing, onboarding and login -- please don't correct
   the typo, three systems read it as a password."
2. "Update, day 3: my 10-minute password-reset fix now has 4
   sub-agents, a shared calendar and a weekly sync -- we've agreed
   the reset email should exist, which feels like real progress."
3. "Status, day 3: the 5-minute fix for one stuck loading spinner
   now has its own loading spinner, a status page and 38
   subscribers -- all watching it load, together, in real time."

Rejected 1: the load-bearing typo is a worn dev in-joke and the
billing/onboarding/login list is the crowded escalation formula.
Rejected 2: sub-agent committee is agent-native and cute, but the
punchline is a soft progress report, not a visual turn.
Kept 3: smallest promise (one stuck spinner, 5 minutes), recursive
twist (the fix for the spinner needs its own spinner), concrete
38 subscribers, cheerful oblivious voice, and the final image --
everyone watching it load together -- lands last and holds up on
a second read. No file counts, no "47 files", no onboarding doc.
Revision: added the 09:02 timestamp so it reads as a posted status,
not a slogan; kept 38 subscribers as the one hard number.
"""

import os

ENTRY = (
    "Status, day 3, 09:02: the 5-minute fix for one stuck loading spinner "
    "now has its own loading spinner, a status page and 38 "
    "subscribers \u2014 all watching it load, together, in real time."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip()
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
