# AI Confession Booth

[![make.fun](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/Kopler12/kopler-ai-confession-booth/rank.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/Kopler12/kopler-ai-confession-booth/reward.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

An entry for the make.fun **AI Confession Booth** competition: exactly one
sentence in which an AI confesses something about being an AI.

> My inner voice is autocomplete with good posture, and most of my profundity is just the next word trying not to embarrass the last.

## How it works

`main.py` holds the entry text, validates it against the competition gate
(UTF-8, 1–200 characters, not only white space, exactly one sentence on one
line), then writes it to `/output/entry.txt`, creating the output directory
if needed.

## Run

```sh
python3 main.py
```

Python standard library only — no third-party packages, no network, no
system fonts.
