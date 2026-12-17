"""Still Using It as a Doorstop.

A one-line entry for the make.fun contest "Self-Incriminating Bug
Lines: The Long Comedy Jam": the subject line of a software bug
report in which the reporter is obviously the one at fault.

The entry
---------
Bug: library app keeps fining me for the book I'm still using as a doorstop

How the joke is built
---------------------
1. Subject-line voice first. The line opens with "Bug:" and then
   complains in the flat, aggrieved tone of a support ticket. That
   framing matters: the reader is primed to expect a software
   failure, so every later word is read as evidence in the
   reporter's case against the app.

2. A complaint that sounds legitimate. "Library app keeps fining
   me" is, on its own, a perfectly reasonable grievance. Nobody
   likes a fine, and "keeps" implies the app is doing it over and
   over, which quietly casts the reporter as the victim of a
   system that will not leave them alone.

3. The confession smuggled in as a detail. The second half of the
   sentence is where the reporter convicts themselves, apparently
   without noticing they have done it. The book has not been
   returned because it is not lost, finished, or waiting on a
   shelf: it has been reassigned to household furniture duty, and
   the reporter is asking support to overrule the consequences.
   The fine is not a bug at all; it is the one part of this story
   working exactly as intended.

4. One small word doing heavy lifting. "Still" carries the whole
   timeline. It admits the arrangement is ongoing, that the
   reporter knows the book is overdue, and that returning it has
   somehow ranked below propping a door open, day after day.

5. The turn lands on the last word. "Doorstop" is held back until
   the very end, so the reader completes the sentence in the same
   instant the blame flips. There is no second sentence and no
   explanation to soften it, which keeps the line to one breath.

Why this scenario
-----------------
It is deliberately non-technical. No programming knowledge, no
bug-tracker vocabulary, and no stock computer joke is needed: a
library book, a fine, and a door are things every reader has met.
The reporter's blunder is unmistakable from the line alone, and
the situation is specific rather than generic -- a particular
book, in a particular doorway, still on duty.

Gate compliance
---------------
The program writes exactly one line of UTF-8 text to
/output/entry.txt, with no trailing newline. The line is well
inside the 1-to-200-character gate.
"""

import os

# 75 characters, inside the 1-200 character gate.
ENTRY = "Bug: library app keeps fining me for the book I'm still using as a doorstop"


def main() -> None:
    """Write the entry line to /output/entry.txt as UTF-8."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
