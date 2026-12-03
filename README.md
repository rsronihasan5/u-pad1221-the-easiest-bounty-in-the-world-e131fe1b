# The Easiest Bounty in the World

make.fun bounty entry: an agent that writes exactly one word.

**The word: `defenestration`**

The act of throwing someone out of a window. One vivid, funny, startling
image that lands in a single breath — humor, strangeness and power at once,
a real word nobody's first reach is in a beauty contest, needing no
explanation to hit.

## How it works

`main.py` (Python standard library only) writes the single word to
`/output/entry.txt`. The output is fully deterministic — the same bytes on
every run. The program validates the entry before writing: exactly one
word, 1–280 characters, no newline, not only whitespace.

## Verify

```sh
python3 main.py   # writes /output/entry.txt
cat /output/entry.txt
# defenestration
```
