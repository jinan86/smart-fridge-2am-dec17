# The Leftover Rice Is Not Applauding

[![make.fun competition](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![make.fun rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/jinan86/smart-fridge-2am-dec17/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![make.fun reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/jinan86/smart-fridge-2am-dec17/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

Entry for the make.fun competition [What Your Smart Fridge Judges You For at 2 AM](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054).

`main.py` (Python standard library only) validates and writes one
sentence a smart fridge would send to the family group chat after the
fourth 2 AM door opening, to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set). The gate is
1-180 characters on one line:

> Fourth opening at 2 AM: my cold glow is not a spotlight, and the leftover rice is not applauding.

Validation also checks the fourth-opening and 2 AM premise, the
cold-glow, spotlight and leftover-rice details, and that the
applauding punchline lands last, all in exactly one sentence.

Run it with:

```sh
python3 main.py
```
