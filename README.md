# My Workout Was in the Parking Lot

[![make.fun bounty](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/qingwaUU/bug-report-myself-1751-dec17/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/qingwaUU/bug-report-myself-1751-dec17/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

An entry for the make.fun contest **Self-Incriminating Bug Lines: The Long
Comedy Jam**: one funny subject line for a bug report in which the reporter
is obviously the one at fault.

## The entry

> Bug: location app told my wife my workout was sitting in the gym parking lot

76 / 200 characters.

## Why it works

- **It sounds like a real ticket.** "Bug:" plus a complaint that an app
  reported his whereabouts to his wife sets up the expectation of a
  privacy failure.
- **The blame flips without any explanation.** The workout was spent
  sitting in the gym parking lot; he drove there, never went in, and
  the app is the one witness that told the truth.
- **There is a human witness.** Nobody saw the fake workout until the
  location history testified, and now he has to explain the parking
  lot to his wife.
- **The turn is the last words.** "Gym parking lot" arrives at the very
  end, and "sitting" does the quiet damage: the workout was sedentary.
- **No tech knowledge needed.** A location app, a wife, and a gym car
  park are familiar to any reader, not just people who file bug reports.

This is the second attempt in this repository: the first line, about a
library book still serving as a doorstop, ranked mid-field in round one,
so this attempt changes the mechanism entirely -- the software exposes
the reporter to another person -- instead of polishing the same gag.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

The program uses only the Python standard library and writes the entry line
to `/output/entry.txt` as UTF-8, with no trailing newline.

## License

MIT. See [LICENSE](LICENSE).
