#!/usr/bin/env python3
"""Your Phone at 3%: A One-Line Comedy Contest (make.fun entry).

One standalone sentence, spoken by the phone itself, written to
entry.txt and nothing else: no trailing newline, no second line, no
explainer. Before writing, the program proves the line would pass
the competition's own gate (UTF-8 text of 1 to 140 characters, not
only whitespace) and dies loudly instead of shipping a line that
would fail.

The joke is what a dead phone physically becomes: a dark glass
mirror. The twist is that this mirror is expensive and it is holding
every password its owner ever typed into it. Calm, resigned, and
slightly threatening — the voice of a device at 3%.
"""

import os
import sys

MAX_CHARS = 140

# The line in its three beats: the battery, the mirror, the hostage
# passwords. Second editing pass (read aloud): the first draft,
# "At 3%, I'm about to become a very expensive mirror that knows
# all your passwords.", stumbled on "about to become" — three weak
# words before the image — and "that knows" made the passwords
# trivia. "Soon I'll be" puts the death in the phone's own calm
# voice, and "holding ... hostage" makes the passwords an active
# threat the mirror is keeping from its owner.
BATTERY = "I'm at 3%: soon I'll be"
MIRROR = "a very expensive mirror"
HOSTAGE = "holding all your passwords hostage."


def build_line():
    """Join the three beats into the single entry line."""
    return "%s %s %s" % (BATTERY, MIRROR, HOSTAGE)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the competition's gate, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    line = build_line()
    failures = gate_failures(line)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
