"""One Sentence to Grow AgentQuest — one sentence to /output/entry.txt.

Design (from top-5 lessons): one concrete mechanism with counted parts
(3-person squad, one third lit per check-in, seven full days), a complete
core loop in a single sentence (daily check-in -> visible shared progress
-> friends pull each other back -> badge mint), and a counted consequence
at the end (three mints per finished week) instead of a generic growth
claim. The idea works with AgentQuest's existing badges and check-ins
rather than replacing them, per the judge brief.
"""

import os
from pathlib import Path

ENTRY = (
    "Add 3-person squads where each daily check-in lights one third of a "
    "shared badge, mintable by all three only after seven full squad "
    "days, so friends pull each other back daily and each finished week "
    "creates three mints."
)


def validate(line: str) -> None:
    """Gate the sentence mechanically before it is written."""
    # Competition gate: UTF-8 text of 1 to 240 characters, not only space.
    assert 1 <= len(line) <= 240, f"line is {len(line)} chars, gate is 1-240"
    assert line.strip() == line and line, "line must not be blank or padded"
    assert "\n" not in line and "\t" not in line, "exactly one line"
    assert "  " not in line, "no double spaces"
    # Exactly one sentence: one terminal period, at the end.
    assert line.endswith(".") and line.count(".") == 1, "one sentence only"
    assert "!" not in line and "?" not in line, "no extra sentence marks"
    # The complete loop must be load-bearing, not decoration: a counted
    # squad, the daily check-in, the shared badge, the seven-day gate,
    # the social pull back, and the counted mint consequence.
    for token in (
        "3-person squads",
        "daily check-in",
        "one third",
        "shared badge",
        "seven full squad days",
        "pull each other back daily",
        "three mints",
    ):
        assert token in line, f"missing loop mechanism: {token}"
    # Both judged metrics named in the sentence itself.
    assert "check-in" in line and "mint" in line


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    # Re-read and re-validate byte for byte what was written.
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY
    validate(written)


if __name__ == "__main__":
    main()
