# Build log — CSV column count (31 Dec 2026)

Competition: u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78
"First to pass: CSV column count", $2, first entry passing all 12 hidden
tests wins (earliest receipt; score is pass/fail, not CPU-ranked — the
2,589 existing submissions all show score 1 or 0). Entry fee: none.
Kit downloaded from /c/<slug>/kit, all 21 files sha256-verified against
kit.json, cli/makefun.mjs hash matches.

Rules that decide correctness (competition.yaml): program reads the
only /input/<id>.in, writes /output/<id>.out, no arguments; main.py
(Python 3.13) or main.ts, only one; lines end at LF only (no CR, other
separators are content); a quote toggles the flag wherever it stands,
except a doubled quote inside quotes consumes both and leaves the flag
on; unclosed quote keeps the flag to end of line, next line resets;
empty line = 1 field; answer byte-exact, one decimal + LF per line;
up to 500,000 lines / 12 MB / 1 MB line / 69,999 commas or quotes;
time caps 3 s, 10 s (largest), 12 s (most lines).

## Candidates benchmarked (20 variants, all byte-exact on kit examples)

Local timing, best of 5–7, p1 = 12 MB practice (8,865 lines),
p2 = 500,000 lines. CPU is shared, so figures are indicative.

| # | variant | p1 ms | p2 ms | verdict |
|---|---------|------:|------:|---------|
| 1 | naive byte loop in function | 316 | 287 | simple, slow on p1 |
| 2 | parity split on quotes, count even pieces | 83 | 548 | output conversion dominates p2 |
| 3 | no-quote fast path + parity split | 83 | 626 | fast path check costs |
| 4 | total commas minus odd pieces | 91 | 558 | no gain |
| 5 | translate filter + parity split | 73 | 545 | filter helps p1 |
| 6 | translate filter + fast path | 79 | 614 | no |
| 7 | regex filter + parity split | 164 | 735 | regex filter slow |
| 8 | find-loop over quote/comma | 1108 | 772 | far too slow |
| 9 | map(bytes.count) parity | 72 | 575 | no |
| 10 | str join output | 82 | 535 | baseline output |
| 11 | translate + per-line quoted-span regex | 73 | 579 | per-line regex overhead |
| 12 | count quotes before each comma | 2348 | 3137 | quadratic-ish, rejected |
| 13 | cached output bytes + parity split | 121 | 512 | cache helps p2 |
| 14 | translate + cached output | 72 | 520 | better |
| 15 | list-comp + translate + cache | 73 | 501 | better |
| 16 | inline loop + cache | 81 | 315 | inline beats map/genexp |
| 17 | inline loop + translate + cache | 64 | 312 | strong |
| 18 | inline + no-quote fast path + cache | 91 | 388 | fast path hurts |
| 19 | translate + whole-file quoted-span regex + cache | 77 | 252 | **winner** |
| 20 | whole-file regex, no translate filter | 150 | 407 | filter matters |

Winner (#19): bytes.translate deletes every byte except LF/quote/comma,
one regex pass removes quoted spans (quote pairs; unclosed quote to
end of line), then each line answers 1 + remaining commas, emitted
from a pre-encoded cache. Equivalence: a comma is a boundary iff an
even number of quotes precede it on its line; the doubled-quote escape
consumes two quotes and leaves the flag on — the same state plain
toggling gives, with no comma between the pair — so sequential quote
pairing brackets exactly the non-boundary commas.

## Tests

- All 5 kit examples (ex1, ex2, ex3-corners, p1-practice, p2-lines)
  byte-exact vs reference, run twice to separate output dirs with
  `python3 -P -s main.py`, outputs identical. Whole-run times:
  p1 ~131–216 ms (cap 10 s), p2 ~336–405 ms (cap 12 s).
- Fuzz: 3,000 random files (quotes, commas, NUL, VT, U+2028 bytes,
  backslash, single quotes, empty lines) vs a literal implementation
  of the brief's scanner — 0 mismatches.
- Edges: empty file -> empty answer; one empty line -> "1";
  `"a,b" ,c` -> 2 (scanner, not the brief's printed 3);
  69,999 commas -> 70000; 69,999 quotes -> 1; missing trailing LF
  tolerated.
- Guard: validate() rejects wrong count of counts, zero, negative and
  non-integer counts (negative tests pass); main exits 1 unless
  exactly one .in file is present.
