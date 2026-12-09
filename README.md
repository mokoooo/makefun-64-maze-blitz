[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/mokoooo/makefun-64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/mokoooo/makefun-64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz: Fastest Python Solver Wins

Fast Python 3.13 shortest-path solver for 64 grid mazes.

`main.py` (Python 3.13, standard library only) reads a batch of grid mazes
from `/input/<id>.in` and writes one answer line per maze to
`/output/<id>.out`: the minimum number of 4-directional steps from `S` to
`E`, or `-1` if unreachable. It reads a file and writes a file; standard
input and output are not used.

## Run it

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## How it works

- The whole input file is read once as bytes and split in C.
- Each maze is laid out once in a flat bytearray padded with `#` walls, so
  neighbour checks are plain index arithmetic with no bounds tests and no
  row/column pairs, dicts or sets anywhere.
- Bidirectional breadth-first search from `S` and `E` over a single signed
  distance list: `dist[v]` is `+(d+1)` when reached from `S` at distance `d`
  and `-(d+1)` when reached from `E`. The search tracks the best meeting
  distance found and stops once the two frontiers' depths reach it, which
  is exact. For an unreachable `E` it only ever visits the smaller side's
  connected component.

## Local verification

All three public examples shipped in the kit pass byte-for-byte against
`examples/reference/`:

- `ex1-brief`: match, ~0.020 s wall
- `ex2-edges`: match, ~0.021 s wall
- `p1-practice` (~212,000 cells): match, ~0.047 s wall

(Python 3.13, min of 5 runs.) The kit's official local measurement
(`node cli/makefun.mjs grade-local`, process driver) also passes all 3
cases with score 100.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
