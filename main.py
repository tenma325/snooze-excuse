"""The snooze excuse: nine minutes of peer-reviewed research.

Written for the make.fun bounty called The Funniest
One-Line Excuse for Hitting Snooze, this program writes
exactly one line of text, at most 120 characters, to
/output/entry.txt, as the bounty brief specifies.

The excuse reframes the snooze button as science. The
snoozer was not avoiding the morning; they were running
research, and the nine extra minutes produced a finding:
the bed itself is a peer-reviewed reason to be late. The
mock-academic wording lets the laziest act of the day
borrow the authority of a published study.

Peer review is the twist that keeps this from being a
plain I-was-tired line, and nine minutes is the exact,
honest duration every snooze button actually grants.

This program holds the line, checks the research claim
and the peer-reviewed verdict appear in order, verifies
the 120 character limit, and writes to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "I hit snooze for research: nine more minutes proved my bed is a "
    "peer-reviewed reason to be late."
)


def snooze_becomes_research(text: str) -> bool:
    """Confirm the excuse escalates from snooze to science.

    The line opens with the act, reframes it as research,
    and closes with the peer-reviewed verdict. This helper
    walks those beats in order on the submitted text.
    """
    lowered = text.lower()
    act = lowered.index("hit snooze")
    study = lowered.index("for research")
    verdict = lowered.index("peer-reviewed")
    return act < study < verdict


def snooze_names_nine_minutes(text: str) -> bool:
    """Return True when the line names the snooze duration.

    Nine minutes is the real interval printed on almost
    every alarm clock, and that specificity is what makes
    the excuse feel lived-in rather than invented.
    """
    return "nine more minutes" in text.lower()


def entry_length() -> int:
    """Return the character count the judge will see."""
    return len(ENTRY)


def main() -> None:
    assert entry_length() == len(ENTRY)
    assert snooze_becomes_research(ENTRY), "act, research and verdict must stay in order"
    assert snooze_names_nine_minutes(ENTRY), "the nine minutes must be named"
    assert "\n" not in ENTRY, "bounty gate: exactly one line"
    assert 0 < len(ENTRY) <= 120, "bounty gate: at most 120 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
