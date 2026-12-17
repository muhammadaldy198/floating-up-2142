from pathlib import Path

# Reusable cold email formula: subject variants, a trigger-based
# opener, one low-friction ask, and a follow-up with an easy out.
FORMULA = """SUBJECT - pick one:
1. [FirstName], quick idea for [Company]'s [pain]
2. [Result] for [Company] in [timeframe]?
3. Saw [trigger] - worth a look?

Hi [FirstName],
Saw [Company] [trigger: hiring/launch/new post] and guessed [pain] is eating your team's week. We help [similar companies] [outcome] without [usual cost or hassle] - [proof: result + timeframe].
Worth a 15-minute look Thursday? I'll bring a [specific artifact: teardown/plan/numbers] made for [Company], no pitch deck.
- [Name], [YourCompany]
P.S. Not relevant? Reply "no" and I'll close the loop.

FOLLOW-UP (3 days later):
[FirstName], floating this up. If [pain] isn't a priority, reply "later" and I'll check back next quarter. If it is, say the word and I'll send the [artifact] either way."""


def main() -> None:
    if not 1 <= len(FORMULA) <= 1000 or FORMULA != FORMULA.strip():
        raise ValueError("formula must be 1 to 1000 trimmed characters")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(FORMULA, encoding="utf-8")


if __name__ == "__main__":
    main()
