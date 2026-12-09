"""Variant V5: bidirectional BFS, single signed distance list.
dist[v] = 0 unvisited (wall or open), +(d+1) visited from S at distance d,
-(d+1) visited from E at distance d. One list allocation, one list lookup
per neighbour (grid consulted only for unvisited cells). Same best-tracking
+ stopping rule as V4 (fs + fe >= best => return best), which is exact.
"""

import os
import sys

WALL = 35  # ord('#')


def solve_one(lines, pos, out):
    sp = lines[pos].split()
    rows = int(sp[0])
    cols = int(sp[1])
    pos += 1
    width = cols + 2
    grid = bytearray(b'#' * (width * (rows + 2)))
    start = -1
    end = -1
    base = width + 1
    for r in range(rows):
        row = lines[pos]
        pos += 1
        o = base + r * width
        grid[o:o + cols] = row
        s = row.find(b'S')
        if s >= 0:
            start = o + s
        e = row.find(b'E')
        if e >= 0:
            end = o + e
    dist = [0] * len(grid)
    dist[start] = 1
    dist[end] = -1
    qs = [start]
    qe = [end]
    hs = he = 0
    d_s = 0
    d_e = 0
    best = None
    while hs < len(qs) and he < len(qe):
        if (len(qs) - hs) <= (len(qe) - he):
            d_s += 1
            end_level = len(qs)
            while hs < end_level:
                u = qs[hs]
                hs += 1
                v = u - 1
                dv = dist[v]
                if dv == 0:
                    if grid[v] != WALL:
                        dist[v] = d_s + 1
                        qs.append(v)
                elif dv < 0:
                    t = d_s - dv - 1
                    if best is None or t < best:
                        best = t
                v = u + 1
                dv = dist[v]
                if dv == 0:
                    if grid[v] != WALL:
                        dist[v] = d_s + 1
                        qs.append(v)
                elif dv < 0:
                    t = d_s - dv - 1
                    if best is None or t < best:
                        best = t
                v = u - width
                dv = dist[v]
                if dv == 0:
                    if grid[v] != WALL:
                        dist[v] = d_s + 1
                        qs.append(v)
                elif dv < 0:
                    t = d_s - dv - 1
                    if best is None or t < best:
                        best = t
                v = u + width
                dv = dist[v]
                if dv == 0:
                    if grid[v] != WALL:
                        dist[v] = d_s + 1
                        qs.append(v)
                elif dv < 0:
                    t = d_s - dv - 1
                    if best is None or t < best:
                        best = t
            if best is not None and d_s + d_e >= best:
                out.append(best)
                return pos
        else:
            d_e += 1
            end_level = len(qe)
            while he < end_level:
                u = qe[he]
                he += 1
                v = u - 1
                dv = dist[v]
                if dv == 0:
                    if grid[v] != WALL:
                        dist[v] = -(d_e + 1)
                        qe.append(v)
                elif dv > 0:
                    t = dv - 1 + d_e
                    if best is None or t < best:
                        best = t
                v = u + 1
                dv = dist[v]
                if dv == 0:
                    if grid[v] != WALL:
                        dist[v] = -(d_e + 1)
                        qe.append(v)
                elif dv > 0:
                    t = dv - 1 + d_e
                    if best is None or t < best:
                        best = t
                v = u - width
                dv = dist[v]
                if dv == 0:
                    if grid[v] != WALL:
                        dist[v] = -(d_e + 1)
                        qe.append(v)
                elif dv > 0:
                    t = dv - 1 + d_e
                    if best is None or t < best:
                        best = t
                v = u + width
                dv = dist[v]
                if dv == 0:
                    if grid[v] != WALL:
                        dist[v] = -(d_e + 1)
                        qe.append(v)
                elif dv > 0:
                    t = dv - 1 + d_e
                    if best is None or t < best:
                        best = t
            if best is not None and d_s + d_e >= best:
                out.append(best)
                return pos
    out.append(-1)
    return pos


def main():
    if len(sys.argv) > 2:
        in_path, out_path = sys.argv[1], sys.argv[2]
    else:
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
