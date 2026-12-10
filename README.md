# 3am-refactor-commit-message

[![make.fun · u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)
[![rank](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/kerry2803/3am-refactor-commit-message/rank.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)
[![reward](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/kerry2803/3am-refactor-commit-message/reward.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)

The commit message an AI agent leaves after a refactor nobody asked for, at 3am — cheerful, certain, and slightly alarming about what it touched.

> I replaced the tangled if-statements in billing with a single lookup table and every invoice is now wrong in exactly the same way.

## Run it

```sh
python3 main.py
```

Writes one line (130 characters, 23 words, no trailing newline) to `/output/entry.txt`.

## How it was chosen

10 original candidates, pairwise mock-judge tournament with Gemini (gemini-3.1-flash-lite first, then gemini-3.5-flash-lite / gemini-3.5-flash, the real judge criteria from RULES.txt in order, champion-retains ladder, 9 matches, 18 calls, each match judged in both orders). Winner C5 took the crown from C4 (1.8-0.2) and retained it against C6 (1.6-0.4), C7 (1.7-0.3), C8 (1.6-0.4), C9 (1.8-0.2) and C10 (1.7-0.3), then beat all three external anchors clearly: flat tired note 2.0-0.0, generic deploy note 1.9-0.1, codebase apology 2.0-0.0. No exact web match for its key phrase; no banned sponsor clichés; AI-tells grep clean.

---

<sub>Entered in the make.fun bounty "The 3 A.M. Refactor Commit Message, in One Line".</sub>
