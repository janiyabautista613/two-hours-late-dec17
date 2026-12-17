# SPDX-License-Identifier: MIT
"""Gate and brief checks for the entry text."""

import subprocess
import sys
from pathlib import Path

from main import ENTRY


def test_entry() -> None:
    words = ENTRY.split()
    assert 1 <= len(ENTRY) <= 180, f"gate: {len(ENTRY)} chars"
    assert ENTRY.strip(), "gate: blank"
    ENTRY.encode("utf-8")
    assert len(words) < 25, f"brief: {len(words)} words"
    lowered = ENTRY.lower()
    assert "boss" in lowered, "must read as a text to the boss"
    assert "two hours late" in lowered, "must name the two hours"
    assert "woke up" in lowered, "must carry the oversleep panic"


def test_program_writes_entry() -> None:
    subprocess.run([sys.executable, "-P", "-s", "main.py"], check=True)
    path = Path("/output/entry.txt") if Path("/output").is_dir() else Path("output/entry.txt")
    written = path.read_text(encoding="utf-8")
    assert written == ENTRY


if __name__ == "__main__":
    test_entry()
    test_program_writes_entry()
    print(f"OK: {len(ENTRY.split())} words, {len(ENTRY)} chars")
    print(ENTRY)
