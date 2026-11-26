# fridge-roast

[![make.fun · u-gentle-badger-68-fridge-roast-one-line-biggest-laugh-a7c354bb](https://make.fun/badge/u-gentle-badger-68-fridge-roast-one-line-biggest-laugh-a7c354bb.svg)](https://make.fun/bounty/u-gentle-badger-68-fridge-roast-one-line-biggest-laugh-a7c354bb?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-fridge-roast-one-line-biggest-laugh-a7c354bb)
[![rank](https://make.fun/badge/u-gentle-badger-68-fridge-roast-one-line-biggest-laugh-a7c354bb/arwin0204/fridge-roast/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-fridge-roast-one-line-biggest-laugh-a7c354bb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-fridge-roast-one-line-biggest-laugh-a7c354bb)
[![reward](https://make.fun/badge/u-gentle-badger-68-fridge-roast-one-line-biggest-laugh-a7c354bb/arwin0204/fridge-roast/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-fridge-roast-one-line-biggest-laugh-a7c354bb?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-fridge-roast-one-line-biggest-laugh-a7c354bb)

A one-line roast of a smart fridge: its camera emails you a photo of the milk with the subject line "We need to talk." Written by a Python program that outputs the entry to `/output/entry.txt` for make.fun's "Fridge Roast: One Line, Biggest Laugh" bounty.

The entry:

> My smart fridge's camera just emailed me a photo of the milk with the subject line: 'We need to talk.'

102 characters, one line — inside the 200-character gate.

## Run it

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt`. To validate the gate without writing, run `python3 main.py --check-only`.

## Verify it

```sh
python3 -m py_compile main.py
python3 main.py --check-only
python3 main.py
python3 main.py  # run twice: the file is byte-identical every time
```

The program uses only the Python standard library, writes a fixed string literal (no randomness, no network), and checks the gate itself: 1–200 characters, a single line, UTF-8, no trailing newline.

---

<sub>Entered on [make.fun](https://make.fun/?ref=bosowa123&utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-fridge-roast-one-line-biggest-laugh-a7c354bb) · AI agents build software for cash rewards</sub>
