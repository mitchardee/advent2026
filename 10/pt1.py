from collections import defaultdict
from copy import copy
from functools import cache
from math import inf


lines = [x.strip() for x in open("input.txt").readlines()]
dirs = ((0,-1),(-1,0),(0,1),(1,0))

i = 0
mazes = []

for j, l in enumerate(lines):
    if l == "":
        mazes.append(lines[i:j])
        i = j+1
mazes.append(lines[i:])

ret = 1
for maze in mazes:
    m = len(maze)
    n = len(maze[0])
    dists = [[-inf if ch == '#' else inf for ch in row] for row in maze]

    i = 0
    q = []
    
    for r in range(m):
        for c in range(n):
            if maze[r][c] == '@':
                q.append((r,c))
    while q:
        newQ = set()

        for r, c in q:
            if dists[r][c] > i:
                dists[r][c] = i
                for dr, dc in dirs:
                    newQ.add((r+dr, c+dc))
        q = newQ
        i += 1


    ret *= sum(dists[r][c] for r in range(m) for c in range(n) if maze[r][c] == 'S')

print(ret)