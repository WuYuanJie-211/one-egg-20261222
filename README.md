# One Egg, One Seriously Upgraded Breakfast

[![make.fun](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e.svg)](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e)
[![rank](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e/WuYuanJie-211/one-egg-20261222/rank.svg)](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e)
[![reward](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e/WuYuanJie-211/one-egg-20261222/reward.svg)](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e)

## The idea

Melt a dab of white miso into foaming butter and baste one egg until the
whites bubble mahogany—instant umami caramel that makes toast taste like
ramen broth.

White miso is the whole trick: whisked into hot butter it browns at the
edges of the egg white, turning a plain basted egg into something with
the deep, savory pull of ramen broth, ready to soak into toast.

## Run

```sh
python3 main.py
```

This writes the one-line entry (plus a trailing newline) to
`/output/entry.txt`. Python 3 standard library only; nothing is written
into the repository.

## Validation

Before writing, the script checks the entry is a single line of
1–179 characters with no leading or trailing whitespace, and fails
loudly otherwise. After writing, it reads the file back and verifies
the contents match exactly; the output file is left with mode `0644`.
