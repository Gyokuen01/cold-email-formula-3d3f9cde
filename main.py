#!/usr/bin/env python3
"""Cold email formula: tournament of variants, deterministic winner."""
import os
import sys

HEADER = (
    "Fill once, reuse for any product — swap every [bracket], then delete "
    "this line: [Name] [Company] [Trigger] [Pain] [Result] [Peer] "
    "[Product] [Role]"
)

SUBJECTS = """Subject (pick 1):
1. [Company] + [Pain]?
2. Saw [Trigger] — one idea
3. How [Peer] fixed [Pain]
4. [Result] for [Company]?"""

BODY = """Hi [Name] — saw [Company] [Trigger: hired / launched / opened ___]. Teams at that stage usually hit [Pain], so we built [Product] to help [Role] get [Result] without [extra work/cost].
[Peer] used it to [specific result + timeframe].

Want a 1-page teardown showing how [Company] could do the same? Just reply "send" — no call needed.

— [Your name]"""

FOLLOWUPS = """Follow-up (day 3):
Hi [Name], floating this up. If [Pain] is not a priority, reply "later" and I will close the loop. If it is, reply "send" and the teardown is yours.

Follow-up (day 7):
[Name] — should I close the loop on [Pain]? A yes or no is fine.
— [Your name]"""

PS = 'P.S. No deck, no pitch call — the teardown is one page, yours to keep either way.'


def variant(with_ps):
    parts = [HEADER, "", SUBJECTS, "", BODY]
    if with_ps:
        parts += ["", PS]
    parts += ["", FOLLOWUPS]
    return "\n".join(parts) + "\n"


def score(text):
    points = 0
    points += 3 * text.count('reply "send"')
    points += 2 * text.count("[Peer]")
    points += 2 * ("1-page teardown" in text)
    points += 2 * ("no call needed" in text)
    points += 1 * ("close the loop" in text)
    points += 1 * ("P.S." in text)
    points -= max(0, len(text) - 1000)
    return points


def main():
    candidates = [variant(False), variant(True)]
    valid = [c for c in candidates if 1 <= len(c.strip()) <= 1000]
    winner = max(valid, key=score)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(winner)


if __name__ == "__main__":
    main()
