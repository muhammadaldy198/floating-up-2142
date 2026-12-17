from pathlib import Path

# Cold email formula with branches per trigger type, QC locks,
# and a follow-up ladder. Any product, any sales team.
FORMULA = """SUBJECT by trigger: hiring = "[Name], [n] new [roles] = [pain]?"; launch = "[Company]'s [launch] + [result]?"; funding = "After the raise: [pain] first?"
Hi [Name] - saw [trigger, dated]. If hiring: teams adding [n] [roles] usually drown in [pain]. If launch: new [launch] usually breaks [pain] by week two. If funding: post-raise, [pain] is where budget leaks.
We got [peer] [result] in [timeframe] without [usual cost]. QC: no trigger dated <30 days = don't send. No peer proof = don't send.
Worth 15 min Thu? I'll bring [artifact] built for [Company], not a deck.
- [Name]
P.S. Wrong person? Reply "who" and I'll route it, then vanish.
FOLLOW-UP d3: "[Name], [artifact] is ready either way - want it?" d7: "Closing the loop; reply 'later' and I return next quarter, 'no' and I never do."""


def main() -> None:
    if not 1 <= len(FORMULA) <= 1000 or FORMULA != FORMULA.strip():
        raise ValueError("formula must be 1 to 1000 trimmed characters")
    if "QC:" not in FORMULA:
        raise ValueError("keep the QC locks")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(FORMULA, encoding="utf-8")


if __name__ == "__main__":
    main()
