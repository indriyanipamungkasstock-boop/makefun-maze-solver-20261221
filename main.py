# Fastest Python 3.13 Maze Shortest-Path Solver.
#
# Plain breadth-first search from S, one maze at a time. The maze is copied
# once into a flat grid padded with a wall border, so a move never needs a
# bounds check, and the search stops the moment it first generates E.
# Nothing fancy: on the practice case this is far inside the 1.9 s cap,
# and the reference program for this bounty is the same plain BFS.
import os
from collections import deque

INPUT_DIR = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
OUTPUT_DIR = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')

WALL = 35  # ord('#')


def solve_maze(rows):
    """Fewest moves from S to E in one maze, or -1 when unreachable.

    Breadth-first search from S over a flat grid padded with a wall border,
    so a move never needs a bounds check: every neighbour of a border cell
    is a wall. Cells are numbered row by row; S and E count as open.
    """
    rows_count = len(rows)
    cols = len(rows[0])
    width = cols + 2
    size = (rows_count + 2) * width

    grid = bytearray(b'#' * size)
    start = -1
    target = -1
    for r, row in enumerate(rows):
        base = (r + 1) * width + 1
        grid[base:base + cols] = row
        s = row.find(b'S')
        if s != -1:
            start = base + s
        e = row.find(b'E')
        if e != -1:
            target = base + e

    dist = [-1] * size
    dist[start] = 0
    queue = deque([start])
    append = queue.append
    popleft = queue.popleft
    while queue:
        u = popleft()
        du = dist[u] + 1
        v = u - 1
        if dist[v] < 0 and grid[v] != WALL:
            if v == target:
                return du
            dist[v] = du
            append(v)
        v = u + 1
        if dist[v] < 0 and grid[v] != WALL:
            if v == target:
                return du
            dist[v] = du
            append(v)
        v = u - width
        if dist[v] < 0 and grid[v] != WALL:
            if v == target:
                return du
            dist[v] = du
            append(v)
        v = u + width
        if dist[v] < 0 and grid[v] != WALL:
            if v == target:
                return du
            dist[v] = du
            append(v)
    return -1


def main():
    in_files = [f for f in os.listdir(INPUT_DIR) if f.endswith('.in')]
    in_file = in_files[0]
    with open(os.path.join(INPUT_DIR, in_file), 'rb') as fh:
        data = fh.read()
    out_file = in_file[:-3] + '.out'

    answers = []
    for block in data.split(b'\n\n'):
        rows = block.split(b'\n')
        if rows and rows[-1] == b'':
            rows.pop()  # the file's final LF starts no further row
        answers.append(str(solve_maze(rows)))

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, out_file), 'w') as fh:
        fh.write('\n'.join(answers) + '\n')


main()
