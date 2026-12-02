# Apakah semua air sama?

Entry for the make.fun bounty
`u-coral-stork-91-apakah-semua-air-sama-09b3382a` — "Apakah semua air sama?"
($2, winner-take-all, program/v1).

## What the program does

`main.py` (Python 3.13, standard library only) writes exactly one line of
Bahasa Indonesia text to `/output/entry.txt`: a witty, sharp one-line answer
to "Apakah semua air sama?" — whether all water is the same, and why.

The output is a fixed string constant, so the program is fully deterministic:
every run produces byte-identical output.

## How to run it

```sh
python3 main.py
```

It creates `/output` if missing, writes `/output/entry.txt` (UTF-8, one line,
1–140 characters), and sets the file mode to 0644. It never touches the
permissions of `/output` itself.
