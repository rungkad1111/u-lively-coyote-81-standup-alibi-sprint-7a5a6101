# Standup Alibi Sprint entry (Python 3.13, standard library only).
#
# This program writes one single-sentence excuse for missing the morning
# standup meeting to the output directory as entry.txt, in one byte-exact
# write, so every run produces exactly the same file.
#
# The excuse (143 characters, one sentence):
#   "Sorry I missed standup — the office plant I watered once has filed a
#   restraining order, and HR told me to keep my distance until it's
#   resolved."
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
from pathlib import Path

ENTRY = (
    "Sorry I missed standup \u2014 the office plant I watered once has filed "
    "a restraining order, and HR told me to keep my distance until it's "
    "resolved."
)


def main() -> None:
    # Gate guard: the sealed scorer only judges UTF-8 text of 1 to 180
    # characters, so refuse to write an entry that would fail the gate.
    encoded = ENTRY.encode("utf-8")
    if not 1 <= len(ENTRY) <= 180:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside the 1-180 gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(encoded)


if __name__ == "__main__":
    main()
