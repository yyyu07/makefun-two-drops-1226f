"""Two Drops Left: The Passive-Aggressive Coffee Machine Note.

Prints exactly one family-friendly line: a note taped to a shared
coffee machine after finding two drops left in the pot.
"""

LINE = (
    "To whoever left two drops: congrats, you invented the world's "
    "smallest refill. Next time please finish the pot or brew more "
    "— the rest of us brought mugs, not thimbles."
)


def main() -> None:
    """Print the note, guarding the single-line and length rules."""
    assert "\n" not in LINE, "note must be a single line"
    assert len(LINE) <= 180, "note must be at most 180 characters"
    print(LINE)


if __name__ == "__main__":
    main()
