# One Egg, One Seriously Upgraded Breakfast

[![make.fun](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e.svg)](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e)
[![rank](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e/WuYuanJie-211/one-egg-20261222/rank.svg)](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e)
[![reward](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e/WuYuanJie-211/one-egg-20261222/reward.svg)](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e)

A one-line entry for the make.fun bounty: one egg, seriously upgraded
with chili crisp instead of plain oil.

## How to run

```sh
python3 main.py
```

This writes the entry text to `/output/entry.txt` (creating `/output`
if needed, mode `0644`, one trailing newline, exit code 0). Before
writing, the entry is validated against the bounty contract: a single
line, no leading/trailing whitespace, and 1–199 characters (the entry
is 156). The write itself is atomic — the text lands in a temporary
file inside `/output`, is chmodded to `0644`, then renamed over any
previous entry — so a reader never sees a half-written file. It uses
only the Python 3 standard library, is deterministic, and never
writes into the repository itself, which keeps it safe to run from a
read-only checkout.
