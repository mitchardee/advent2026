from collections import defaultdict
from copy import copy
from functools import cache


lines = [list(x.strip()) for x in open("input.txt").readlines()]
dirs = ((0,-1),(-1,0),(0,1),(1,0))
m = len(lines)
n = len(lines[0])

traces = {
    '|' : (1,3),
    '-' : (0,2),
    'F' : (2,3),
    '7' : (0,3),
    'L' : (1,2),
    'J' : (0,1),
    '#' : tuple()
}
revTraces = {y : x for x, y in traces.items()}
revAntiTraces = {tuple(i for i in range(4) if i not in y) : x for x, y in traces.items()}
costs = {
    '|' : 2,
    '-' : 3,
    'F' : 5,
    '7' : 7,
    'L' : 11,
    'J' : 13
}

def cost(ch, r, c):
    return (r + 1000*c + 1) * costs[ch] if ch in costs else 0

def inBounds(r, c):
    return 0 <= r < m and 0 <= c < n

#0 for unavailable, 1 for available, 2 for required
def availableDir(r, c, dir):
    if not inBounds(r, c):
        return 0
    
    ch = lines[r][c]

    if ch == '.':
        return 1
    return 2 * ((dir + 2) % 4 in traces[ch])
    
#Assuming that the given character is '.'
def getTrace(r, c):
    traceC = [[],[],[]]
    for d, (dr, dc) in enumerate(dirs):
        traceC[availableDir(r+dr, c+dc, d)].append(d)
    if len(traceC[2]) == 2:
        return revTraces[tuple(traceC[2])]
    if len(traceC[0]) == 2:
        return revAntiTraces[tuple(traceC[0])]
    return '.'

q = [(r, c) for r in range(m) for c in range(n) if lines[r][c] == '.']

while q:
    newQ = set()
    for r, c in q:
        if inBounds(r, c) and lines[r][c] == '.' and (ch := getTrace(r, c)) != '.':
            lines[r][c] = ch
            for dr, dc in dirs:
                newQ.add((r+dr, c+dc))

    q = newQ

print(sum(cost(ch, r, c) for r, row in enumerate(lines) for c, ch in enumerate(row)))