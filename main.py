#!/usr/bin/env python3
"""Your Phone at 3%: A One-Line Comedy Contest (make.fun entry, v2).

Upgrade of the v1 entry ("I'm at 3%: soon I'll be a very expensive
mirror holding all your passwords hostage."), which ranked 1991 of
2757 in round 1 and fell to 2804 of 3543 in round 2 (score 442001
both rounds). The mirror metaphor was clever but abstract: no scene,
no owner doing anything, and the laugh was a smile at best. The
judge brief weighs a real laugh with a surprising twist (criterion
2) above originality, clarity, and phone voice, so v2 trades the
metaphor for a concrete scene the owner is caught in.

The joke: the phone has just enough charge for one useful act and
refuses it. Instead of calling for help, it spends its death
watching its owner hunt for the charger the owner is literally
sitting on. The twist lands in the last four words, the owner is
the accused, and every reader has sat on that cable.

One standalone sentence, spoken by the phone itself, written to
entry.txt and nothing else: no trailing newline, no second line, no
explainer. Before writing, the program proves the line would pass
the competition's own gate (UTF-8 text of 1 to 140 characters, not
only whitespace) and dies loudly instead of shipping a line that
would fail.
"""

import os
import sys

MAX_CHARS = 140

# The line in its three beats: the battery, the refused rescue, and
# the charger under the owner. First draft of this version read
# "I'm at 3%: I could call for help, but I'd rather spend my last
# power watching you hunt for the charger you're sitting on."
# (121 chars) -- "spend my last power" is bookkeeping, not a death,
# and it delays the twist. The second editing pass replaces it with
# "die watching": shorter, the phone's own calm spite, and the
# punchline arrives sooner.
BATTERY = "I'm at 3%:"
REFUSAL = "I could call for help, but I'd rather die watching you"
CHARGER = "hunt for the charger you're sitting on."


def build_line():
    """Join the three beats into the single entry line."""
    return "%s %s %s" % (BATTERY, REFUSAL, CHARGER)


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
