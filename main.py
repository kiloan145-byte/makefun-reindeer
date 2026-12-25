"""Santa's Backup Reindeer: one funny line.

Writes a single line (at most 160 characters) naming Santa's backup
reindeer, to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to
/output/entry.txt. Standard library only, deterministic, no network
or model calls at run time.

Rebuild angle: the incumbent glow joke (Dimmer at 40%) sat in a
saturated field of nose-glow names. Custody leaps to a divorce
custody schedule instead: Santa only gets him every other
Christmas, and Rudolph loses the harness by midnight. The name
lands in the first two words and the deadline is the final word.
"""

import os

LINE = (
    "Meet Custody, Santa's backup reindeer: Santa gets him every "
    "other Christmas, and Rudolph surrenders the harness by midnight."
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
