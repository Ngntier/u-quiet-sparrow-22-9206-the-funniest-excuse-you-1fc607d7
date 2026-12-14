"""Emit one oversleeping excuse for the make.fun entry file."""

import os
from pathlib import Path


# A domestic legal dispute, settled entirely under the covers:
# a precise filing time and a sentence with no early release.
EXCUSE = (
    "My duvet filed for custody at 6:07 a.m., and the pillow court "
    "sentenced me to breakfast in bed, no parole."
)


def destination() -> Path:
    """Resolve the output path, honouring the grader's directory."""
    root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    root.mkdir(parents=True, exist_ok=True)
    return root / "entry.txt"


def main() -> None:
    destination().write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
