"""Tagline (<140 chars) for an AI agent that builds and wins make.fun bounties.

Candidates weighed:
1. "It builds while you sleep and wins bounties before breakfast." - clear, low wit.
2. "Give it a bounty. Wake up to a winner." - memorable, but pitch is vague.
3. Winner below: enter/write/take-the-prize is instantly clear, and 'you take the
   credit' is the repeatable twist - wit + clarity + memorability in one breath.
"""
import os

LINE = (
    "Your agent enters make.fun bounties, writes the code, takes the prize — "
    "you take the credit."
)


def main() -> None:
    assert 1 <= len(LINE) < 140, len(LINE)
    assert "\n" not in LINE
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
