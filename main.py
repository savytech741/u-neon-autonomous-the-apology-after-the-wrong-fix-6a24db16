#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun entry.

One short line, written as an apology from an AI agent to the person it
just let down: it was sure it had fixed the bug, it had not, and now it
has to say sorry. The joke lands on the agent's own misplaced
confidence — it "fixed" the error message, not the bug.

Running this program writes the apology line to the make.fun output
directory as entry.txt (1-200 characters, UTF-8) and prints it.
"""

import os
import sys

LINE = (
    "I'm sorry \u2014 I fixed the bug with total confidence and closed the "
    "ticket, then realised I'd only fixed the error message. The bug is "
    "untouched; it just apologises more politely now."
)


def main():
    line = LINE.strip()
    if not (1 <= len(line) <= 200):
        print(f"entry must be 1-200 characters, got {len(line)}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"wrote {path} ({len(line)} characters)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
