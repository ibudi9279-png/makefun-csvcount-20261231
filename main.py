"""CSV column count: fields per line, honoring quoted commas.

Candidate selection (benchmarked locally on the kit practice files,
12 MB / 8,865 lines and 500,000 lines; 20 variants, all byte-exact):
naive byte loop, parity split on quotes, total-minus-odd pieces,
find-loop, quote-count-before-comma, regex filtering, translate
filtering, cached output bytes, and whole-file quoted-span removal.
The winner filters the input down to the only bytes that matter
(LF, double-quote, comma) with bytes.translate, removes quoted
spans with one regex pass, then counts the commas left on each line.

Why span removal matches the brief's scanner: a comma is a field
boundary exactly when an even number of double-quotes precede it on
its line. The doubled-quote escape inside quotes consumes two
quotes and leaves the flag on, which is the same state plain toggling
gives after those two quotes, and no comma sits between them, so
parity alone decides every comma. Pairing quotes sequentially
(1st-2nd, 3rd-4th, ...) therefore brackets exactly the odd-parity
regions; an unclosed final quote brackets the rest of its line.
Removing those spans leaves only boundary commas, and the field
count of a line is one more than that. An empty line keeps no
commas and counts one field.
"""

import os
import re
import sys

# Delete every byte except LF (10), double-quote (34) and comma (44):
# nothing else can change a count, whatever script or control it is.
_DELETE = bytes(b for b in range(256) if b not in (10, 34, 44))
# A quoted span: opening quote, any run without quote or LF, and the
# closing quote when there is one (absent = unclosed to end of line).
_QUOTED = re.compile(rb'"[^"\n]*"?')
# Pre-encoded answers for the common small counts.
_CACHE = [str(i).encode() + b"\n" for i in range(1000)]


def validate(counts, n_lines):
    """Guard: exactly one positive count per input line."""
    if len(counts) != n_lines:
        raise ValueError(
            f"{len(counts)} counts for {n_lines} input lines")
    if any(not isinstance(c, int) or c < 1 for c in counts):
        raise ValueError("every field count must be a positive integer")


def solve(data):
    """Return the answer bytes for one input file's bytes."""
    if data and not data.endswith(b"\n"):
        data += b"\n"
    stripped = _QUOTED.sub(b"", data.translate(None, _DELETE))
    lines = stripped.split(b"\n")[:-1]
    counts = [1 + line.count(b",") for line in lines]
    validate(counts, data.count(b"\n"))
    out = b"".join(
        _CACHE[c] if c < 1000 else str(c).encode() + b"\n" for c in counts
    )
    if counts and not out.endswith(b"\n"):
        raise ValueError("answer must end with LF")
    return out


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    if len(names) != 1:
        print(f"expected one .in file in {in_dir}, found {len(names)}",
              file=sys.stderr)
        return 1
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    try:
        answer = solve(data)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as fh:
        fh.write(answer)
    return 0


if __name__ == "__main__":
    sys.exit(main())
