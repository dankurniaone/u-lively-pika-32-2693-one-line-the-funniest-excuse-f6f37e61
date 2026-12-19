#!/usr/bin/env python3
"""One-line excuse entry for make.fun bounty u-lively-pika-32-2693."""

import os
from pathlib import Path

LINE = "Sorry I'm late, my dog buried my work badge by the tomato plants, and security wouldn't accept a photo of the hole as ID."


def output_dirs():
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(Path(env_dir))
    candidates.append(Path("/output"))
    candidates.append(Path("./output"))
    return candidates


def main():
    written = []
    for directory in output_dirs():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(LINE + "\n", encoding="utf-8")
            written.append(str(target))
        except OSError:
            continue
    print(LINE)
    return 0 if written else 1


if __name__ == "__main__":
    raise SystemExit(main())
