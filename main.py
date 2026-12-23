"""Santa's Backup Reindeer: one funny line.

Writes a single line (at most 160 characters) naming Santa's backup
reindeer, to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to
/output/entry.txt. Standard library only, deterministic, no network
or model calls at run time.
"""

import os

LINE = (
    "Meet Dimmer, Santa's backup for Rudolph: she glows at a tasteful "
    "40%, bright enough to land, never enough to upstage him."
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
