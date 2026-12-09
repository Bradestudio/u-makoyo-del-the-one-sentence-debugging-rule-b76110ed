# The One-Sentence Debugging Rule — make.fun entry

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/Bradestudio/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/Bradestudio/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

## The entry (175 characters, one sentence)

> When a bug only appears on one machine, stop reading the code and diff the environments first — same image, same versions, same config; drift hides where the code looks clean.

## Why it works

The trap is real and expensive: a bug that only reproduces on one
machine sends developers hunting through code that is not broken,
sometimes for hours. The rule names the move instead of the
frustration — stop reading the code, diff the environments, and it
lists exactly what to compare (image, versions, config), so a
developer or coding agent can apply it the same day with no extra
tooling. The closing clause ("drift hides where the code looks
clean") makes it stick mid-debug: it tells you *where* to look when
the code looks innocent.

## How it works

`main.py` (Python stdlib only, no network, no clock) writes the rule
to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`),
deterministic and byte-identical across runs, with no trailing
newline. It gate-checks the line before writing: 1–200 characters,
exactly one sentence, a single line, non-blank, no leading/trailing
whitespace.

Run it:

```sh
python3 -P -s main.py
```

Verify the gate:

```sh
python3 -c "t=open('entry.txt',encoding='utf-8').read(); print(len(t), t.count('.'), repr(t))"
```
