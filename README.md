# Alarm Line: Nine More Minutes

[![make.fun](https://make.fun/badge/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a/IqbalRebel21/musecloe-alarmline-20261226/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a/IqbalRebel21/musecloe-alarmline-20261226/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a)

Entry for the make.fun bounty
[One Line You Say to Your Alarm Clock](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a):
one line muttered to a ringing alarm by someone who absolutely does
not want to get up (1–160 characters), judged pairwise on being spoken
to the alarm first, then a specific half-asleep bargain or lie, how
caught a snooze-hitter feels, a deadpan sleepy voice, and compactness.

## How it works

`main.py` drafts twelve candidates from different strategies — snooze
math, negotiating with tomorrow-me, blaming yesterday-me, a fake
emergency for the boss, the gym bag packed by a stranger — scores each
against the judge's published brief in its own order, and plays every
pair head-to-head. A polish round then merges the winning structure
with the most concrete detail (the alarm hidden under the pillow) and
re-judges the variants in the same pool. The winner must pass the hard
gate: a single line of 1–160 characters, no explanation attached.

The winning line:

> Nine more minutes and tomorrow-me will put you across the room, yesterday-me hid you under my pillow and called that a plan.

## Run

```sh
python3 main.py
```

Writes the winning line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(fallback `/output/entry.txt`) and prints it. The full pairwise
rankings are printed to stderr for inspection. Deterministic, no
dependencies beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).
