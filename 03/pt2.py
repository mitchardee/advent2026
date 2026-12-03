from collections import Counter, defaultdict
from functools import cache, reduce
from itertools import combinations, product
from math import inf, prod
from operator import mul


lines = [x.strip() for x in open("input.txt").readlines()]
trees = [[i for i, c in enumerate(line) if c == '#'] for line in lines]

m = len(lines)
n = len(lines[0])

def check(r, c):
    return 0 <= r < m and 0 <= c < n and lines[r][c] == '#'

ret = 0

cols = [[] for _ in range(n)]
for i, line in enumerate(trees):
    for j in line:
        for j0 in range(j):
            for i0 in cols[j0]:
                di = i - i0
                dj = j - j0
                if check(i0 + dj, j0 - di) and check(i + dj, j - di):
                    ret += 1

        cols[j].append(i)

print(ret)