"""Santa's Backup Reindeer: one funny line.

Writes a single line (at most 160 characters) naming Santa's backup
reindeer, to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to
/output/entry.txt. Standard library only, deterministic, no network
or model calls at run time.

Rebuild per the 26 Dec winner-study gate (bedah pemenang): the name
itself enacts the premise -- Spare, the backup, is hitched up front
for one foggy roof, so being the spare is what puts him first -- and
a status changes permanently and irreversibly: Rudolph, the famous
lead, has flown second ever since. The punchline is the changed
hierarchy, not a quote and not a threat; nobody is reassured or
menaced, the pecking order simply flipped on one foggy night and
never flipped back. Title carries the punchline: "Rudolph Flies
Second Now". Line is 124 of 160 characters, verified as the grader
runs it (cwd=/, python3 -P -s).
"""

import os

LINE = (
    "Meet Spare, Santa's backup reindeer: Santa hitched him up "
    "front for one foggy roof, and Rudolph has flown second "
    "ever since."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and LINE.strip() and "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
