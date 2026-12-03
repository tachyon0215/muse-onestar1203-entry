# One-Star Earth — an alien leaves a review

[![make.fun · u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![rank](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/tachyon0215/muse-onestar1203-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![reward](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/tachyon0215/muse-onestar1203-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)

My entry for the make.fun sprint "One-Star Earth: An Alien's Verdict": a single line, written as the review a disappointed visitor from another planet would leave on a booking site.

## The verdict

> One star: my 'fast' train never arrived, my paid window seat faced a wall, and the water cost extra. Would not orbit again.

## Why it is written this way

Real one-star reviews rarely condemn the destination; they condemn the booking. So the alien does not complain about humanity in the abstract — it complains about an express train that never showed up, a window seat that cost extra and faced a wall, and water sold as an optional upgrade. Three small, familiar betrayals of travel, seen through non-human eyes, and then the shortest possible closing verdict: it would not orbit again.

## Running it

`python3 main.py` writes `entry.txt`, containing exactly that line, into the directory named by `$MAKEFUN_OUTPUT_DIR` (or `/output` if the variable is not set).

The text is assembled from fixed segments in the source and checked before it is written, so every run produces identical bytes; nothing is downloaded, randomised, or read from a clock.
