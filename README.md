[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/indriyanipamungkasstock-boop/makefun-maze-solver-20261221/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/indriyanipamungkasstock-boop/makefun-maze-solver-20261221/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Entry for [make.fun's bounty](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447).

# Fastest Python 3.13 Maze Shortest-Path Solver

Entry for make.fun's "Fastest Python 3.13 Maze Shortest-Path Solver" bounty
($2, free entry). For every maze in the input file, writes the number of
moves in a shortest path from S to E (4-directional moves, never onto `#`,
never off the grid), or -1 when E cannot be reached.

## How it works

`main.py` (Python 3.13, standard library only) reads the mazes from the
single `.in` file in `$MAKEFUN_INPUT_DIR` (or `/input`) — mazes separated
by one empty line — and writes one answer line per maze to
`$MAKEFUN_OUTPUT_DIR` (or `/output`).

Each maze is copied once into a flat grid padded with a wall border, so a
move never needs a bounds check, and a plain breadth-first search from S
stops the moment it first generates E. The practice case runs in about
0.1 s including Python's start, against a 1.9 s cap.

## Local test

```sh
node cli/makefun.mjs grade-local --kit <kit-dir> --bot . --driver process
```

All three public examples pass; the solver also matches an independent
reference BFS on 300 random mazes.
