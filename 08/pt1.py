from collections import defaultdict
from copy import copy
from functools import cache


lines = [x.strip().split() for x in open("input.txt").readlines()]
seed = lines[0][-1]
l = int(lines[1][-1]) - 1
r = l + int(lines[2][-1])

s = seed
i = 0

while len(s) < r:
    x = len(s)
    s += s[i:2*i+1][::-1]
    i += 1

print(s[l:r])