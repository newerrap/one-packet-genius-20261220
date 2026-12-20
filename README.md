[![make.fun · u-bryanphan-one-packet-one-genius-upgrade-2ed9c040](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)
[![rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/newerrap/one-packet-genius-20261220/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)
[![reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/newerrap/one-packet-genius-20261220/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)

# One Packet, One Genius Upgrade

> Whisk a spoonful of Kewpie mayo with the seasoning packet and hot noodle water into a glossy, silky emulsion that coats every strand with rich, tangy, tonkotsu-like depth.

## Why this upgrade works

Mayonnaise is already an egg-and-oil emulsion, so whisking a spoonful into the hot seasoning liquid finishes the job a tonkotsu shop does with hours of simmering bones: the fat and emulsifiers bind into the broth instead of floating on top, turning thin, watery seasoning into a glossy, clinging sauce. It needs no extra cooking, no special equipment, and no ingredient most kitchens don't already have, yet the payoff reads as restaurant-grade — silky body, rounded tang, and a rich coating that clings to every strand instead of pooling in the bowl.

## How to run

```bash
python3 main.py
```

By default the entry is written to `/output/entry.txt`. Override the output location with the `MAKEFUN_OUTPUT_DIR` environment variable:

```bash
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

`main.py` is self-contained (Python standard library only, no network access) and asserts that the written sentence is between 1 and 180 characters before writing it.
