# Pitch a Game in One Line

[![make.fun · u-shino-pitch-a-game-in-one-line-a0014c57](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)
[![rank](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/DizellaCapital/u-shino-pitch-a-game-in-one-line-a0014c57/rank.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)
[![reward](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/DizellaCapital/u-shino-pitch-a-game-in-one-line-a0014c57/reward.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)

One line that sells a game idea to a publisher — a [make.fun](https://make.fun) bounty entry by [@dizellacapital](https://make.fun/r/qxacafna).

## The line

> **LAST NPC: you are the only villager who knows the hero is coming — hide the quest items, warn the chickens, survive the cutscene.**

A pitch, not a quip: the game is named in caps, the hook is a fresh premise (the NPC's side of the hero's story — nobody in the field pitches from the villager's side), and the line conjures a concrete moment of play in three verbs: hide the quest items, warn the chickens, survive the cutscene. Clear on a first read, no hype words, no filler.

## How it works

`main.py` (stdlib only) writes the line to `MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output`), validates it is a single line of 1–140 characters and at most 140 bytes, and verifies the write by reading it back. The entry is exactly 129 characters / 131 bytes, with no trailing newline.

```sh
python3 main.py
```
