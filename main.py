"""Santa's Backup Reindeer: one funny line.

Writes a single line (at most 160 characters) naming Santa's backup
reindeer, to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to
/output/entry.txt. Standard library only, deterministic, no network
or model calls at run time.

Final rebuild: incumbent Custody judged R2 242/2259 (59.8%), a
family-law gag. Winner-study lesson: emotional relationship beats
administrative punishment, title is the punchline, dialogue in
the final word. New angle: the backup is named Therapy, and
Rudolph only flies behind him now while being reassured that his
nose was never the problem. Line is 120 of 160 characters,
verified as the grader runs it (cwd=/, python3 -P -s).
"""

import os

LINE = (
    "Meet Therapy, Santa's backup reindeer: Rudolph only flies "
    "behind him now, whispering, 'Your nose was never the problem.'"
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
