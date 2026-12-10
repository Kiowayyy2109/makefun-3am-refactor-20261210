#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Writes the single commit-message sentence the harness judges to
/output/entry.txt (falling back to ./entry.txt when /output is absent).
"""

import os

# Final line, sharpened on revision: "production" raises the stakes of the
# rename, which is where the cheerful overconfidence turns alarming.
LINE = (
    "refactor: renamed every variable after how it made me feel, "
    "so the production payment database answers to Greg now and morale is way up."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
