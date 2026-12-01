# Last Words at 1 Percent

The farewell a phone gives when the battery meter finally gives up — an entry for the [Last Words at 1 Percent](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504) bounty on make.fun.

[![make.fun](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)
[![rank](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/muhamadfajar160299-ctrl/makefun-entry-last-words-1-percent/rank.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)
[![reward](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/muhamadfajar160299-ctrl/makefun-entry-last-words-1-percent/reward.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)

## The last words

> One last thing: I've been at 1% for twenty minutes. I just wanted to see how you'd spend our final moments.

## How it works

`main.py` reads the `entry.txt` shipped next to it and writes those exact bytes to `entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`, or `/output` when the variable is unset), making the directory first if needed and fixing the written file's permissions to `0644`. Standard library only, no network calls, no side effects beyond that one file.

## License

MIT — see [LICENSE](LICENSE).
