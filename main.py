"""My Workout Was in the Parking Lot.

A one-line entry for the make.fun contest "Self-Incriminating Bug
Lines: The Long Comedy Jam": the subject line of a software bug
report in which the reporter is obviously the one at fault.

The entry
---------
Bug: location app told my wife my workout was sitting in the gym parking lot

How the joke is built
---------------------
1. Subject-line voice first. The line opens with "Bug:" and then
   complains in the flat, aggrieved tone of a support ticket.
   The reader is primed to expect a software failure, so every
   later word is read as evidence in the reporter's case
   against the app.

2. A complaint that sounds legitimate. "Location app told my
   wife" is, on its own, a real grievance: an app reporting
   your whereabouts to your spouse sounds like a privacy bug,
   and the reporter casts himself as the victim of a snitch.

3. The confession smuggled in as a detail. What the app told
   her is the problem. The workout he claimed to be doing was
   spent sitting in the gym parking lot: he drove to the gym,
   never went in, and let the location history testify. The
   app is not buggy at all; it is the one witness that told
   the truth, and he is asking support to silence it.

4. A human witness raises the stakes. Nobody else saw the
   fake workout until the app reported it. The reporter is
   not out a few dollars; he has to explain the parking lot
   to his wife, which is the conversation the ticket is
   really trying to prevent from happening again.

5. The turn lands on the last words. "Gym parking lot" is held
   back until the very end, and "sitting" does the quiet
   damage: the workout was sedentary, in a car, outside the
   building where the exercise was supposed to happen. The
   reader completes the sentence in the same instant the
   blame flips, with no second sentence to soften it.

Why this scenario
-----------------
It is deliberately non-technical. No programming knowledge, no
bug-tracker vocabulary, and no stock computer joke is needed:
a location app, a wife, and a gym car park are things every
reader has met. The reporter's blunder is unmistakable from
the line alone, and the situation is specific rather than
generic -- one man, one car, one whole workout spent sitting
outside the gym he told his wife he was inside.

Gate compliance
---------------
The program writes exactly one line of UTF-8 text to
/output/entry.txt, with no trailing newline. The line is well
inside the 1-to-200-character gate.

Iteration note
--------------
This is the second attempt in this repository. The first line,
about a library book still serving as a doorstop, ranked in
the middle of the round-one field: a mild, witness-free gag.
This line changes the mechanism entirely -- the software
exposes the reporter to another person -- rather than
polishing the same physical-object joke.
"""

import os

# 76 characters, inside the 1-200 character gate.
ENTRY = (
    "Bug: location app told my wife my workout was sitting "
    "in the gym parking lot"
)


def main() -> None:
    """Write the entry line to /output/entry.txt as UTF-8."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
