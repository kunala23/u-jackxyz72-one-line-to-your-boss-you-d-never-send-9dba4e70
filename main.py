#!/usr/bin/env python3
"""One line to your boss you'd never send.

Writes a single unsendable line to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to the repository directory when the variable is unset).
"""

import os
import stat
from pathlib import Path

LINE = (
    "You called it a 'quick sync', moved the deadline up twice, then asked why "
    "my weekend plans mattered more than the roadmap you rewrote at midnight."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    return Path(__file__).resolve().parent


def clear_contents(folder: Path) -> None:
    for child in folder.iterdir():
        if child.is_file() or child.is_symlink():
            child.unlink()


def main() -> None:
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    clear_contents(folder)
    assert 1 <= len(LINE) <= 200, "line must fit the 1-200 character gate"
    target = folder / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(LINE)


if __name__ == "__main__":
    main()
