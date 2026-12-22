#!/usr/bin/env python3
"""Your Phone at 3%: one line, spoken by the dying phone.

Second editing pass (read aloud, power verbs): the first version
read "At 3%, I'm about to become a very expensive mirror that
knows all your passwords." "About to become" is three soft words
before the image, and "that knows" makes the passwords trivia.
"Soon I'll be" puts the death in the phone's own calm voice, and
"holding ... hostage" turns the passwords into an active threat
the dark mirror is keeping from its owner. The joke is physical:
a dead phone really is an expensive mirror, and everything the
owner needs is locked behind that glass.
"""

import os
import sys

MAX_CHARS = 140
LINE = "I'm at 3%: soon I'll be a very expensive mirror holding all your passwords hostage."


def gate_failures(text):
    failures = []
    if not text.strip():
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
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
