"""Write a two-line reusable image prompt to entry.txt.

Line 1 is the prompt itself: swap in any subject and it still describes
a believable photograph. Line 2 names the single concrete detail the
prompt forces into every picture it makes.
"""

import os
from pathlib import Path

PROMPT_LINE = (
    "Photograph [subject] in low evening sun, one long shadow "
    "stretching across the ground toward camera"
)
DETAIL_LINE = "one long shadow toward camera"


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def entry_text() -> str:
    # The trailing newline counts toward the 140-character gate, so it is
    # included in the length check below rather than added afterwards.
    text = PROMPT_LINE + "\n" + DETAIL_LINE + "\n"
    assert 1 <= len(text) <= 140, len(text)
    assert len(text.splitlines()) == 2
    return text


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
