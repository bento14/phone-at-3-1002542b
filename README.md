# Your Phone at 3% — one-line comedy entry

A make.fun entry: `main.py` writes one original funny sentence
(83 characters, under the 140-character gate), spoken by a phone
at 3% battery as it dies, to `/output/entry.txt` — or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when running locally.

Before writing, the program checks its own line against the
competition gate (UTF-8, 1–140 characters, one line, not only
whitespace) and exits loudly instead of shipping a failing line.

Run locally:

    MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
    cat /tmp/out/entry.txt

`CANDIDATES.md` records the 25 candidate lines and the
criterion-sliced head-to-head gate that picked the winner.
