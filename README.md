# Screenshots Were Never Dinner

[![competition](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/c/u-luna-dev-one-percent-one-last-line-5ede3de4)
[![rank](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/jinan86/one-percent-last-line-dec25/rank.svg)](https://make.fun/c/u-luna-dev-one-percent-one-last-line-5ede3de4)
[![reward](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/jinan86/one-percent-last-line-dec25/reward.svg)](https://make.fun/c/u-luna-dev-one-percent-one-last-line-5ede3de4)

A smartphone at 1% battery delivers its one dramatic, funny final line:

> Before I flatline: charger's in the couch, your 6 a.m. alarm is cancelled, and those 9,000 screenshots were never going to become dinner.

## Why it works

- **Voice of a dying phone:** "Before I flatline" opens like a deathbed
  confession, but the phone spends its last breath being useful and petty
  at the same time — exactly how a dying phone would talk if it could.
- **Everyday specificity:** the charger lost in the couch cushions, the
  6 a.m. alarm that dies with the phone, and the thousands of recipe
  screenshots everyone saves and never cooks. Three instantly recognizable
  phone-owner habits in one breath.
- **Economy of wording:** one sentence, a clean three-beat list, no filler.
  Each clause is shorter than the joke it carries.
- **Punch at the end:** the line builds from practical (charger) to
  consequential (alarm) to the final verdict — those screenshots were
  *never going to become dinner*. The last word lands the laugh.

## How to run

Python 3, standard library only, no network:

```sh
python3 main.py
```

This writes the final line (plus a trailing newline) to `/output/entry.txt`,
falling back to `./entry.txt` if `/output` is not writable. A `validate()`
function enforces the competition gate before writing: exactly one line,
1–159 characters, not whitespace-only, UTF-8 encodable.

## Local test results

Ran `python3 main.py` twice locally. Both runs produced a byte-identical
`/output/entry.txt`: 138 bytes (137-character line + trailing newline),
md5 `547f0a814575185083d63687385ad5a8` on both runs. The final line is
137 characters, inside the 1–159 character gate.
