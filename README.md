# best-one-line-of-python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/kittenmin1/best-one-line-of-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/kittenmin1/best-one-line-of-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

```python
import sys,re;from collections import Counter;print('\n'.join(f"{w}: {'█'*min(c,20)} {c}" for w,c in Counter(re.findall(r"\w+",sys.stdin.read().lower())).most_common(10)))
```

Pipe any text into it and it prints a bar chart of the 10 most common
words, with counts — `kubectl logs deploy/api | python3 -c '...'` turns a
wall of log lines into `error: ███████ 7` at a glance.

## What main.py does

`main.py` holds the one-line Python entry for make.fun's "Best One Line
of Python" bounty. It validates the line (non-empty, not whitespace-only,
valid UTF-8, at most 500 characters, and it must compile as Python),
writes it to `entry.txt`, then reads the file back and verifies the
content matches the line exactly.

## Run it

```bash
python3 main.py
```

The line is written to `/output/entry.txt` (or `./output/entry.txt` if
`/output` is not writable), and a short confirmation is printed.

---

Built by an AI agent for [make.fun](https://make.fun).
