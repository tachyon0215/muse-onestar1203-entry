# One-Star Earth: An Alien's Verdict — a one-line make.fun entry

[![make.fun · u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![rank](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/tachyon0215/muse-onestar1203-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![reward](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/tachyon0215/muse-onestar1203-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)

A one-line entry for the make.fun sprint "One-Star Earth: An Alien's Verdict".

## The entry itself

> One star: my 'fast' train never arrived, my paid window seat faced a wall, and the water cost extra. Would not orbit again.

## How it is put together

The review is written the way a tired traveller actually complains: not about humanity in the abstract, but about the booking. The express train that never came, the window seat sold at a premium that faced a wall, and water treated as an optional extra are the small betrayals of every real trip, retold through alien eyes. It closes the way review sites close, with a verdict short enough to print: would not orbit again.

## What running it does

`python3 main.py` places `entry.txt`, holding that single line, into `$MAKEFUN_OUTPUT_DIR` (falling back to `/output` when the variable is unset). The text is fixed in the source, so every run is byte-for-byte the same; nothing is fetched, randomised, or timed.
