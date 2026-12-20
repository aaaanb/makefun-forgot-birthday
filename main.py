#!/usr/bin/env python3
"""Entry generator: excuse for forgetting a birthday."""

import os
from pathlib import Path

LINE = (
    "I didn't forget your birthday — I was giving you the rare gift of "
    "suspense, and honestly, the suspense aged better than we have."
)
MAX_CHARS = 200


def validate(line: str) -> None:
    if len(line) > MAX_CHARS:
        raise ValueError(f"the line runs over {MAX_CHARS} characters")
    if "\n" in line:
        raise ValueError("the entry must be a single line")


def check_premise(line: str) -> None:
    # The excuse must deny forgetting, reframe the delay as a gift,
    # and land the aging punchline as the final beat.
    lowered = line.lower()
    for cue in ("didn't forget", "birthday", "gift of suspense"):
        if cue not in lowered:
            raise ValueError(f"the birthday excuse lost its cue: {cue}")
    if not lowered.endswith("aged better than we have."):
        raise ValueError("the aging punchline must close the line")


def output_folder() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    sandbox = Path("/output")
    if sandbox.is_dir() and os.access(sandbox, os.W_OK):
        return sandbox
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    validate(LINE)
    check_premise(LINE)
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except OSError:
        pass
    print(LINE)  # the judge reads entry.txt; stdout is for humans


if __name__ == "__main__":
    main()
