"""One Sentence to Grow AgentQuest — one sentence to /output/entry.txt.

Design (judge brief + top-5 lessons): one buildable mechanism, not a
marketing claim. The loop is complete in a single sentence: a user
invites two friends (acquisition), each daily check-in lights one third
of a shared squad badge (visible progress), an unlit third pings its
owner at 8pm (a timed rescue nudge before the day is lost), and seven
complete days let all three mint it to their profiles and restart for
three mints next week (the payoff is shown on the profile, and the
loop repeats instead of ending). It works with the existing profiles,
badges and check-ins instead of replacing them, and every number is
load-bearing: two friends, 7 days, one third, 8pm, seven complete
days, three mints next week.
"""

import os
from pathlib import Path

ENTRY = (
    "Let users invite two friends to a 7-day squad badge: each daily "
    "check-in lights one third, an unlit third pings its owner at 8pm, "
    "and seven complete days let all three mint it to their profiles "
    "and restart for three mints next week."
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
    # The complete loop must be load-bearing, not decoration: the invite
    # hook, the timed squad badge, the daily check-in lighting one third,
    # the 8pm rescue ping, the seven-day gate, the profile mint, and the
    # weekly restart that makes the loop repeat.
    for token in (
        "invite two friends",
        "7-day squad badge",
        "daily check-in lights one third",
        "unlit third pings its owner at 8pm",
        "seven complete days",
        "all three mint it to their profiles",
        "restart for three mints next week",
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
