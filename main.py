"""Expert, Aged Nine.

A one-line entry for the make.fun contest "Self-Incriminating Bug
Lines: The Long Comedy Jam": the subject line of a software bug
report in which the reporter is obviously the one at fault.

The entry
---------
Bug: my chess app promoted me to expert; my nine-year-old nephew
has made every move since March, at one biscuit per game.

How the joke is built
---------------------
1. Subject-line voice first. The line opens with "Bug:" and then
   files its complaint in the flat, aggrieved tone of a support
   ticket. The reader is primed to expect a software failure, so
   every later word is read as evidence in the reporter's case
   against the app.

2. A complaint that sounds legitimate. "My chess app promoted me
   to expert" could, for half a second, be a real rating bug: an
   algorithm that over-promotes its users. The reporter casts
   himself as a man embarrassed by an honour he did not earn,
   which sounds almost modest.

3. The confession smuggled in after the semicolon. The second
   half of the line quietly admits why the promotion is a
   problem: he has not played a single move himself. The app is
   not buggy at all; it rated the account correctly. The fraud
   is entirely on the reporter's side of the screen, and he has
   helpfully documented it in his own ticket.

4. The accomplice is nine years old. A child made every move,
   so the adult's expert title belongs to someone who still has
   a bedtime. The age is the humiliation beat: the reporter did
   not hire a grandmaster or a cheating engine, he recruited his
   nephew, and the nephew was better than him.

5. The wage is one biscuit per game. Not money, not a cut of
   any prize -- a biscuit. The tiny payment prices the
   reporter's integrity precisely and turns the scheme into a
   cosy household arrangement, with a going rate and presumably
   a biscuit tin that empties on schedule.

6. It has run since March. The date is the duration beat: this
   is not one weak evening but months of organised fraud, game
   after game. By the time the app promoted him, the arrangement
   was old enough to have traditions, and the reporter is only
   filing now because the title made it official.

7. The last words are the price tag. The line ends on "one
   biscuit per game", so the final thing the reader learns is
   what an expert rating costs in this household. Ending on the
   wage rather than the crime keeps the tone cosy instead of
   sordid, and the smallness of the number is the punchline the
   whole confession has been walking toward.

Why this scenario
-----------------
It is deliberately non-technical. No programming knowledge, no
bug-tracker vocabulary, and no stock computer joke is needed:
a chess app, a nephew, and a biscuit are things every reader
has met. It also avoids the saturated lanes of this contest --
no deleted file, no locked account, no resignation email sent
to the wrong person, no wife discovering the truth. The
mechanism is active fraud by proxy: the reporter was not caught
out by software, he ran a small criminal enterprise and the
software innocently kept the books.

Gate compliance
---------------
The program writes exactly one line of UTF-8 text to
/output/entry.txt, with no trailing newline. The line is 122
characters, inside the 1-to-200-character gate.

Iteration note
--------------
This is the third attempt in this repository. The first line,
about a library book still serving as a doorstop, ranked in the
middle of the field; the second, about a workout spent sitting
in the gym parking lot, also ranked mid-field. Both were passive
gags -- a man caught out by an object, a man exposed by an app.
This line changes the mechanism to active fraud by proxy rather
than polishing either earlier joke: the reporter organised the
crime, hired the accomplice, and set the wage himself.
"""

import os

# 122 characters, inside the 1-200 character gate.
ENTRY = (
    "Bug: my chess app promoted me to expert; my nine-year-old "
    "nephew has made every move since March, at one biscuit per game."
)


def main() -> None:
    """Write the entry line to /output/entry.txt as UTF-8."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
