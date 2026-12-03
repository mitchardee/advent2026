from collections import Counter, defaultdict
from functools import cache, reduce
from itertools import combinations, product
from math import inf, prod
from operator import mul


lines = [x.strip() for x in open("input.txt").readlines()]
trees = [{i for i, c in enumerate(line) if c == '#'} for line in lines]
print(lines)
print(trees)
m = len(lines)
n = len(lines[0])

ret = 0

for i, line in enumerate(trees):
    for x, y in combinations(line, 2):
        z = abs(y - x)
        if i + z < m and x in trees[i+z] and y in trees[i+z]:
            ret += 1

print(ret)