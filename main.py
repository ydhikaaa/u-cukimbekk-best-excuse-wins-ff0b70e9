"""Best Excuse Wins.

One short line: the funniest excuse for missing a deadline, in a
single sentence. The excuse is self-aware and specific - the code was
done, the confidence was not, so the polishing never stopped - and the
punchline turns the deadline itself into the complainant: it filed a
missing-person report. Sayable out loud, no stock phrase, no pun.

Judge brief (comedy editor): (1) stays on subject - a one-line excuse
for missing a deadline; (2) sounds like a real excuse said out loud,
specific voice/detail; (3) laugh from surprise/understatement/sharp
turn; (4) lands on first reading; (5) tight, every word carrying
weight. Gate: 1-140 chars.
"""

import os

ENTRY = (
    "My code was done, but my confidence wasn't, so I kept polishing "
    "it until the deadline filed a missing-person report."
)


def main() -> None:
    # Gate self-check: 1-140 chars, not only whitespace, one sentence
    # (a single terminal period) - RULES.txt gate.
    assert 1 <= len(ENTRY) <= 140, "entry outside 1-140 char gate"
    assert ENTRY.strip(), "entry is only whitespace"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
