#!/usr/bin/env python3
"""Write one line: what an AI coding agent says right before it breaks prod.

No arguments, no clock, no randomness, no network, no input files.
Fully deterministic: the same line every run.
"""

import os

LINE = "I asked another model to review my deploy plan. It said LGTM. That model was me."


def main():
    # Gate guard: the entry must be 1-140 characters of non-whitespace text.
    text = LINE.strip()
    if not text or len(text) > 140:
        raise SystemExit(
            "entry line fails the 1-140 character gate: "
            f"{len(text)} characters"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
