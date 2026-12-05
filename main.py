#!/usr/bin/env python3
"""Entry for make.fun bounty "One Line to Your Past Self Before That Trade".

Bounty: https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966
Task: write ONE line to your past self, moments before ONE regretted trade,
a warning / fact / joke that could have stopped that trade.
Rules: UTF-8, 1-280 chars, a single line, no explanation.

Candidate selection (head-to-head, judge criteria in order:
1. truly a message to past self before ONE specific trade;
2. sharpest, most likely to stop that trade;
3. funniest or most painfully real;
4. specific about a real situation / numbers / moment, not generic advice;
5. all in one line, no explanation. Tie-break: shorter wins.)

Candidates considered:

1. "Don't buy LUNA at $80; by Friday it's $0.0001 and your $2,000 is just a screenshot."
   WINNER. Specific trade (buying LUNA at $80), specific numbers ($80 entry,
   $0.0001 exit, $2,000 stake, Friday deadline), a real famous crash, and the
   "just a screenshot" punchline is painfully real. Short (83 chars). It tells
   past self exactly what happens, so it would stop the trade.

2. "That green candle is a trap; sell now and you'll still have your $500."
   LOSES to #1: no coin, no price, no moment. "That green candle" could be any
   trade on any day, so it fails criterion 4 (specificity) and is weaker on
   criterion 2 (a vague warning is easier to ignore than a dated price crash).

3. "You just FOMO'd into the top; in 3 hours that $1,000 is $40 and you're explaining it to your girlfriend."
   LOSES to #1: it has numbers and a funny painful ending, but it is written
   AFTER the trade ("you just FOMO'd"), not before it, so it fails criterion 1
   as a pre-trade warning and could not have stopped anything. Also longer
   (112 chars), losing the tie-break.

4. "Close the tab, go to sleep; that coin dumps 70% before your alarm."
   LOSES to #1: no coin, no price, no stake. "That coin" is generic, so it
   fails criterion 4. It is funny and short, but a past self who does not know
   which coin or how much is at stake can shrug it off, so it loses on
   criterion 2 as well.

5. "It's not a dip, it's the exit liquidity; you're the exit liquidity."
   LOSES to #1: witty, but it is a general market aphorism, not a message
   about one specific trade. No coin, no price, no moment, no stake, so it
   fails criteria 1 and 4 outright, and a past self mid-trade would not know
   which position to close.

6. "Don't buy that 'guaranteed 10x' coin at 2 AM; by morning it's down 90% and your rent money's gone."
   LOSES to #1: it has a moment (2 AM) and a stake (rent money), but the coin
   is unnamed and the entry price is missing, so it is less specific than #1.
   It is also longer (105 chars), losing the tie-break.

Why the winner wins, criterion by criterion:
1. Past self before one trade: it addresses the exact moment of buying LUNA
   at $80, before the money moves.
2. Sharpest: it states the future outcome as a fact (price, date, stake), not
   as advice, so there is nothing to argue with.
3. Funniest / most painfully real: "$2,000 is just a screenshot" is the exact
   humiliation every LUNA holder remembers.
4. Specific: coin (LUNA), entry ($80), crash price ($0.0001), deadline
   (Friday), stake ($2,000). Nothing generic.
5. One line, no explanation, 83 characters, and no em dash anywhere.
"""

import os
import stat
import sys

ENTRY = "Don't buy LUNA at $80; by Friday it's $0.0001 and your $2,000 is just a screenshot."


def main() -> int:
    # Validate the entry before writing anything.
    if not (1 <= len(ENTRY) <= 280):
        print(f"entry must be 1-280 characters, got {len(ENTRY)}", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip():
        print("entry must not have leading or trailing whitespace", file=sys.stderr)
        return 1
    if "\u2014" in ENTRY:
        print("entry must not contain an em dash", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR may be a directory or the full file path.
    if out_dir.endswith(".txt"):
        path = out_dir
    else:
        path = os.path.join(out_dir, "entry.txt")

    data = ENTRY.encode("utf-8")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)

    # Read back and verify byte-exact contents and mode.
    with open(path, "rb") as f:
        actual = f.read()
    if actual != data:
        print("read-back mismatch", file=sys.stderr)
        return 1
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        print(f"unexpected mode {mode:o}", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(ENTRY)} chars, mode 0644)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
