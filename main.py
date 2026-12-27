"""Starting From Zero, Like Directions.

Writes one line to /output/entry.txt for make.fun's "The Song on
Repeat in Your Headphones the Longest" bounty. The line names the
song, stamps how long and when it looped, gives the exact replay
habit (restarting before the fade for one lyric), and closes with
what that lyric turned into. A fixed string written for this
bounty: no network, no clock, no randomness, no input, so every
run is byte-identical.

Usage: python3 main.py (writes /output/entry.txt)
   or  python3 main.py <outdir> for a local check.
"""

import os
import sys

# Intent: the restart-before-the-fade habit is the replay detail
# only a loop listener knows; "directions" is the third beat that
# proves the lyric changed meaning, so the punch stays last.
LINE = (
    "'Fast Car,' 14 weeks of 5:40 a.m. drives after my divorce "
    "— I'd restart before the fade for 'starting from zero, got "
    "nothing to lose,' until it sounded like directions."
)
LIMIT = 200  # bounty cap: one line of at most 200 characters


def main(argv):
    out_dir = argv[1] if len(argv) > 1 else "/output"
    if not LINE.strip() or "\n" in LINE or len(LINE) > LIMIT:
        print("error: line must be one non-empty line within the limit",
              file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
