from collections import defaultdict
from copy import copy


lines = list(x.strip().split('-') for x in open("input.txt").readlines())
conns = defaultdict(set, {a : set(b.split(',')) for a, b in lines})

for x in list(conns.keys()):
    for y in conns[x]:
        conns[y].add(x)

corners = [x for x, y in conns.items() if len(y) == 2]

dists = []

def bfs(x):
    ds = {}
    q = {x}
    d = 0

    while q:
        newQ = set()
        for x in q:
            if x not in ds:
                ds[x] = d
                newQ |= conns[x]

        q = newQ
        d += 1

    dists.append(ds)

for x in corners:
    bfs(x)

print (next(x for x in conns if dists[0][x] == dists[1][x] == dists[2][x] == dists[3][x]))