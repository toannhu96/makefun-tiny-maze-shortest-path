import glob
import os
import sys
from collections import deque


def solve(grid):
    start = end = None
    for i, row in enumerate(grid):
        if start is None and 'S' in row:
            start = (i, row.index('S'))
        if end is None and 'E' in row:
            end = (i, row.index('E'))
    if start is None or end is None:
        return -1
    R, C = len(grid), len(grid[0])
    dist = {start: 0}
    q = deque([start])
    while q:
        cur = q.popleft()
        if cur == end:
            return dist[cur]
        i, j = cur
        for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= a < R and 0 <= b < C and grid[a][b] != '#' and (a, b) not in dist:
                dist[(a, b)] = dist[cur] + 1
                q.append((a, b))
    return -1


def run(text):
    t = text.split()
    count = int(t[0])
    p = 1
    out = []
    for _ in range(count):
        R, C = int(t[p]), int(t[p + 1])
        p += 2
        out.append(str(solve(t[p:p + R])))
        p += R
    return '\n'.join(out) + '\n'


if os.path.isdir('/input'):
    os.makedirs('/output', exist_ok=True)
    for path in sorted(glob.glob('/input/*.in')):
        name = os.path.basename(path)[:-3]
        with open(path) as f:
            result = run(f.read())
        with open(os.path.join('/output', name + '.out'), 'w') as f:
            f.write(result)
else:
    sys.stdout.write(run(sys.stdin.read()))
