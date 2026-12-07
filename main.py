"""One-line roast of overhyped AI agents for make.fun.

The angle: autonomy sold as a team, delivered as a billing loop,
with the unwanted meeting rebranded as independence.
"""
import os
from pathlib import Path

ROAST = (
    "An AI agent is a group chat that bills you: five models argue "
    "in a loop until one books a meeting nobody wanted and calls it autonomy."
)


def check(line):
    if not 1 <= len(line) <= 160:
        raise ValueError("roast must be 1-160 characters")
    if line != line.strip() or "\n" in line or "  " in line:
        raise ValueError("roast must be one clean line")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("roast must be a single sentence")
    if "AI agent" not in line:
        raise ValueError("roast must aim at AI agents")
    return line


def main():
    folder = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(check(ROAST), encoding="utf-8")


if __name__ == "__main__":
    main()
