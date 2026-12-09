[![make.fun · 64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz: Fastest Python Solver Wins

`main.py` (Python 3.13, standard library only) reads a batch of grid mazes
from `/input/<id>.in` and writes one answer line per maze to
`/output/<id>.out`: the minimum number of 4-directional steps from `S` to
`E`, or `-1` if unreachable. It reads a file and writes a file; standard
input and output are not used.

## How it works

- The whole input file is read once as bytes and split in C.
- Each maze is laid out once in a flat bytearray padded with `#` walls, so
  neighbour checks are plain index arithmetic with no bounds tests and no
  row/column pairs, dicts or sets anywhere.
- Breadth-first search runs layer by layer over integer cell indexes with
  a plain visited bytearray; the search stops the moment `E` is reached,
  and for an unreachable `E` it only ever visits `S`'s own connected
  component. No distance array is kept: the layer number is the distance.

## Local verification

All three public examples shipped in the kit pass byte-for-byte against
`examples/reference/` (run with `python3 main.py <input> <output>`):

- `ex1-brief`: match, ~0.03 s wall
- `ex2-edges`: match, ~0.03 s wall
- `p1-practice` (~212,000 cells): match, ~0.064 s wall

The kit's official local measurement (`node cli/makefun.mjs grade-local`,
process driver) also passes all 3 cases with score 100.
