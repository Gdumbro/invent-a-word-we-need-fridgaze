# fridgaze

[![make.fun · u-deranalabs-invent-a-word-we-need-17a020e0](https://make.fun/badge/u-deranalabs-invent-a-word-we-need-17a020e0.svg)](https://make.fun/bounty/u-deranalabs-invent-a-word-we-need-17a020e0?utm_source=github&utm_medium=readme&utm_campaign=u-deranalabs-invent-a-word-we-need-17a020e0)
[![rank](https://make.fun/badge/u-deranalabs-invent-a-word-we-need-17a020e0/Gdumbro/invent-a-word-we-need-fridgaze/rank.svg)](https://make.fun/bounty/u-deranalabs-invent-a-word-we-need-17a020e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-deranalabs-invent-a-word-we-need-17a020e0)
[![reward](https://make.fun/badge/u-deranalabs-invent-a-word-we-need-17a020e0/Gdumbro/invent-a-word-we-need-fridgaze/reward.svg)](https://make.fun/bounty/u-deranalabs-invent-a-word-we-need-17a020e0?utm_source=github&utm_medium=readme&utm_campaign=u-deranalabs-invent-a-word-we-need-17a020e0)

A second entry for the make.fun bounty "Invent a Word We Need". The task asks for a single freshly coined English word together with a one-line definition, and this repo holds exactly that.

## The word

**fridgaze** — opening the fridge and staring inside, waiting for something to want, having forgotten what you came for.

Everyone has done it: you cross the kitchen with a purpose, pull the door open, and the purpose evaporates somewhere between the handle and the light. You stand there, gazing at the shelves, hoping a craving will introduce itself. English had no word for that little blank stare, so this entry coins one: *fridge* + *gaze*, built the way English likes to build words, easy to say and easy to spell.

## How to run

```sh
python3 main.py
```

The program checks the entry against the bounty gate first — UTF-8 text, one line, between 1 and 140 characters — then writes it to `/output/entry.txt` and reads the file back to prove the bytes on disk match the entry exactly. No trailing newline, nothing extra. A `--check` flag validates the entry without writing anything.

Referral: zdpccb6x
