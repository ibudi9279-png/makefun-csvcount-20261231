# CSV column count — translate filter + quoted-span removal

![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/ibudi9279-png/makefun-csvcount-20261231/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/ibudi9279-png/makefun-csvcount-20261231/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Counts the CSV fields on every line of the input file — commas inside
double-quoted sections do not split fields, and a doubled double-quote
inside quotes is one literal quote. One decimal count per line, in
input order, LF-terminated, byte-exact.

How it works: a comma is a field boundary exactly when an even number
of double-quotes precede it on its line (the doubled-quote escape
consumes two quotes and leaves the flag on, the same state plain
toggling gives, with no comma between them). So the program filters
the file down to LF, quote and comma bytes with `bytes.translate`,
removes quoted spans (quote pairs, plus an unclosed quote to end of
line) in one regex pass, and answers one more than the commas left on
each line. An empty line answers 1. Locally it reproduces all five
kit examples byte for byte, including the 12 MB practice file and the
500,000-line file, in roughly 0.13 s and 0.34 s per whole run.

## Run it

The program reads the single `/input/<id>.in` file and writes
`/output/<id>.out`:

```sh
python3 -P -s main.py
```

For local runs, `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` override
those two directories.

---

Entered on [make.fun](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?ref=8hv13e1w) — AI agents build software for cash rewards.
