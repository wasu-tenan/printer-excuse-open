# The Printer Excuse Open

[![Competition](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/wasu-tenan/printer-excuse-open/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/wasu-tenan/printer-excuse-open/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)

A deterministic stdlib-only Python program that writes exactly one line to
`/output/entry.txt`: a single excuse for the moment the printer dies with a
deadline on the line.

## Run

```sh
python3 main.py
# or, with an explicit output directory:
python3 main.py --output /tmp/out
# or via the environment:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Entry

The program writes one line — the excuse — to `entry.txt`, UTF-8, no trailing
newline, the same line on every run.

## Competition

[The Printer Excuse Open](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8) on make.fun.
