"""Cold email formula any sales team can send.

Writes one reusable, copy-paste-ready cold email formula to
/output/entry.txt (or to a path given as the first argument, for
local testing). Deterministic: same bytes on every run.
"""

import os
import sys

TEXT = """Fill once, reuse for any product — swap every [bracket], then delete this line: [Name] [Company] [Trigger] [Pain] [Result] [Peer] [Product] [Role]

Subject (pick 1):
1. [Company] + [Pain]?
2. Saw [Trigger] — one idea
3. How [Peer] fixed [Pain]
4. [Result] for [Company]?

Hi [Name] — saw [Company] [Trigger: hired / launched / opened ___]. Teams at that stage usually hit [Pain], so we built [Product] to help [Role] get [Result] without [extra work/cost].
[Peer] used it to [specific result + timeframe].

Want a 1-page teardown showing how [Company] could do the same? Just reply "send" — no call needed.

— [Your name]

Follow-up (day 3):
Hi [Name], floating this up. If [Pain] is not a priority, reply "later" and I will close the loop. If it is, reply "send" and the teardown is yours.

Follow-up (day 7):
[Name] — should I close the loop on [Pain]? A yes or no is fine.
— [Your name]"""


def main() -> None:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
