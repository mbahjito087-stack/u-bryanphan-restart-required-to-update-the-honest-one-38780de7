#!/usr/bin/env python3
"""Honest restart popup: one line, no mercy for unsaved tabs."""

import os
from pathlib import Path

# Timing is everything: open with the exact bureaucratic popup
# wording everyone recognises, then spring the false choice --
# restart now and watch the tabs die, or snooze and let the
# machine take them at 3 a.m. The cowardice is the punchline,
# so it lands last, after the betrayal has had a beat to sink in.
POPUP = (
    "Restart required to install updates: lose your 40 unsaved "
    "tabs now, or snooze and we'll take them at 3 a.m. while "
    "you sleep, like cowards."
)


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    line = POPUP.strip()
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry must be 1-199 chars, got {len(line)}")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be one non-blank line")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"({len(line)} chars -> {target})")


if __name__ == "__main__":
    main()
