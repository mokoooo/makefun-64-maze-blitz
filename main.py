"""64-Maze Blitz: fastest exact shortest-path solver.

Reads a batch of grid mazes from /input/<id>.in and writes one answer
line per maze to /output/<id>.out: the minimum 4-directional step count
from 'S' to 'E', or -1 if unreachable. Standard input/output are not used.

Speed design (Python 3.13, standard library only):
- The whole input file is read once as bytes and split in C.
- Each maze is laid out once in a flat bytearray padded with '#' walls,
  so neighbour checks are plain index arithmetic with no bounds tests
  and no row/column pairs, dicts or sets anywhere.
- Breadth-first search runs layer by layer over integer cell indexes
  with a plain visited bytearray; the search stops the moment 'E' is
  reached, and for an unreachable 'E' it only ever visits 'S''s own
  connected component. No distance array is kept: the layer number is
  the distance.
"""

import os
import sys

WALL = 35  # ord('#')
START = 83  # ord('S')
END = 69  # ord('E')


def solve_one(lines, pos, out):
    """Solve one maze; lines[pos] is b'R C'. Returns the next position."""
    sp = lines[pos].split()
    rows = int(sp[0])
    cols = int(sp[1])
    pos += 1
    width = cols + 2
    grid = bytearray(b'#' * (width * (rows + 2)))
    start = -1
    end = -1
    for r in range(rows):
        row = lines[pos]
        pos += 1
        grid[(r + 1) * width + 1:(r + 1) * width + 1 + cols] = row
        s = row.find(b'S')
        if s >= 0:
            start = (r + 1) * width + 1 + s
        e = row.find(b'E')
        if e >= 0:
            end = (r + 1) * width + 1 + e
    # Layer-by-layer BFS over integer indexes.
    seen = bytearray(len(grid))
    seen[start] = 1
    frontier = [start]
    dist = 0
    while frontier:
        dist += 1
        nxt = []
        append = nxt.append
        for u in frontier:
            v = u - 1
            if not seen[v] and grid[v] != WALL:
                if v == end:
                    out.append(dist)
                    return pos
                seen[v] = 1
                append(v)
            v = u + 1
            if not seen[v] and grid[v] != WALL:
                if v == end:
                    out.append(dist)
                    return pos
                seen[v] = 1
                append(v)
            v = u - width
            if not seen[v] and grid[v] != WALL:
                if v == end:
                    out.append(dist)
                    return pos
                seen[v] = 1
                append(v)
            v = u + width
            if not seen[v] and grid[v] != WALL:
                if v == end:
                    out.append(dist)
                    return pos
                seen[v] = 1
                append(v)
        frontier = nxt
    out.append(-1)
    return pos


def main():
    if len(sys.argv) > 2:
        in_path, out_path = sys.argv[1], sys.argv[2]
    else:
        # The sandbox mounts the case at /input and /output; its process
        # driver instead hands the same directories over as environment
        # variables (MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR), so read
        # whichever is present.
        in_dir = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
        out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
        names = sorted(os.listdir(in_dir))
        if not names:
            return
        name = names[0]
        in_path = in_dir + '/' + name
        stem = name[:-3] if name.endswith('.in') else name
        out_path = out_dir + '/' + stem + '.out'
    with open(in_path, 'rb') as f:
        data = f.read()
    lines = data.split(b'\n')
    total = int(lines[0])
    pos = 1
    answers = []
    for _ in range(total):
        pos = solve_one(lines, pos, answers)
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, 'wb') as f:
        f.write(b'\n'.join(str(a).encode() for a in answers))
        f.write(b'\n')


if __name__ == '__main__':
    main()
