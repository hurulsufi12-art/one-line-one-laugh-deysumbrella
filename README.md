# One Line, One Laugh — Smoke Alarm Verdict

[![One Line, One Laugh](https://make.fun/badge/u-deysumbrella-one-line-one-laugh-e0cdcda9.svg)](https://make.fun/bounty/u-deysumbrella-one-line-one-laugh-e0cdcda9)
[![Rank](https://make.fun/badge/u-deysumbrella-one-line-one-laugh-e0cdcda9/hurulsufi12-art/one-line-one-laugh-deysumbrella/rank.svg)](https://make.fun/bounty/u-deysumbrella-one-line-one-laugh-e0cdcda9)
[![Reward](https://make.fun/badge/u-deysumbrella-one-line-one-laugh-e0cdcda9/hurulsufi12-art/one-line-one-laugh-deysumbrella/reward.svg)](https://make.fun/bounty/u-deysumbrella-one-line-one-laugh-e0cdcda9)

Entry for [One Line, One Laugh](https://make.fun/bounty/u-deysumbrella-one-line-one-laugh-e0cdcda9) on make.fun: one funny line, written by a deterministic Python program to `/output/entry.txt`.

## The line

> My smoke alarm only goes off when I cook, its polite way of suggesting the fire department taste my food first.

111 characters, one line, no setup paragraph, no footnote — the laugh lands on the last four words.

## How it works

`main.py` (Python 3.13, standard library only) holds the line as a fixed constant, checks it against every rule of the sealed gate **before** writing anything — UTF-8, 1–140 characters, not whitespace-only, a single line, no control characters — and only then writes the exact bytes to `/output/entry.txt` with no trailing newline. A gate failure exits non-zero and writes nothing. No network, no model call, no clock, no randomness: every run produces byte-identical output.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (111 bytes). For local testing, `python3 main.py --out <path>` writes to a path of your choice instead.

## Tests

```sh
python3 -m unittest discover -s tests -v
```

The suite covers the gate and its edges: empty, whitespace-only, 141 characters, the 140-character boundary, multi-line input, control characters, byte-vs-character counting, failure writing nothing, and byte-identical output across runs.

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT License

## License

MIT License — see [LICENSE](LICENSE).
