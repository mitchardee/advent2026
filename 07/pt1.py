from collections import defaultdict
from copy import copy
from functools import cache


lines = list(x.strip().split() for x in open("input.txt").readlines())
info = {x[0] : x[1:] for x in lines}

@cache
def trace(s):
    sInfo = info[s]
    if 'at' in sInfo:
        x, y = sInfo[-1].split(',')
        return int(x), int(y)
    if sInfo[-2] == 'from':
        x, y = sInfo[1].split(',')
        x1, y1 = trace(sInfo[-1])
        return int(x) + x1, int(y) + y1
    if sInfo[1] == 'between':
        x0, y0 = trace(sInfo[2])
        x1, y1 = trace(sInfo[-1])
        return (x0 + x1) / 2, (y0 + y1) / 2

print(trace("SHOVEL"))