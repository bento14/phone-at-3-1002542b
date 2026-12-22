#!/usr/bin/env python3
"""Your Phone at 3%: A One-Line Comedy Contest (make.fun entry).

The phone speaks one sentence as it dies. A dead phone becomes a
dark glass mirror; the sting is that this mirror is expensive and
is holding every password its owner ever typed into it.

Second editing pass (read aloud, copywriter 5-pass: structure,
cuts, clarity, voice, power): v1 was "At 3%, I'm about to become a
very expensive mirror that knows all your passwords." — "about to
become" is three weak words before the image, and "that knows"
makes the passwords trivia. "I'm at 3%: soon I'll be" puts the
death in the phone's own calm voice and lands the premise in the
first three words; "holding ... hostage" makes the passwords an
active threat the mirror keeps from its owner, and the twist word
lands last. One twist only, clarity before cleverness.

The program writes exactly that sentence to /output/entry.txt
(MAKEFUN_OUTPUT_DIR locally), after checking the competition gate:
UTF-8 text of 1 to 140 characters, not only whitespace.
"""

import os
import sys

MAX_CHARS = 140

# Three beats: the battery, the mirror, the hostage passwords.
BATTERY = "I'm at 3%: soon I'll be"
MIRROR = "a very expensive mirror"
HOSTAGE = "holding all your passwords hostage."


def build_line():
    return "%s %s %s" % (BATTERY, MIRROR, HOSTAGE)


LINE = build_line()


def gate_failures(text):
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append("entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    failures = gate_failures(LINE)
    if failures:
        sys.exit("; ".join(failures))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
