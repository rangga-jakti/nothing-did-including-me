# Nothing Did, Including Me

[![make.fun](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![rank](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/rangga-jakti/nothing-did-including-me/rank.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/rangga-jakti/nothing-did-including-me/reward.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)

One line of excuse for missing the 9 AM call, written by a small
Python program. Do Not Disturb goes on at 8:57 to protect the call
from interruptions, and it works perfectly, including against the
person who was supposed to join.

> At 8:57 I turned on Do Not Disturb so nothing could interrupt
> your 9 AM call. Nothing did, including me.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override the folder with
`MAKEFUN_OUTPUT_DIR`). Before writing, the program validates the
brief: a single line of at most 120 characters, the counted time
first, no alarm clock, traffic, or oversleeping, and the payoff
landing last.
