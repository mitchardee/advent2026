from collections import Counter, defaultdict
from math import prod


line = open("input.txt").readline().strip()

pos = 'roygbv'
posI = {x : i for i, x in enumerate(pos)}
posI['r'] = 6
trans = defaultdict(dict)

for i in range(6):
    for j in range(6):
        trans[pos[i]][pos[j]] = (j - i) % 6 + (6 if j == i else 0)


l = sorted(line, key=lambda x: posI[x], reverse=True)

p = 'r'
ret = 0

for c in l:
    ret += trans[p][c]
    p = c

print(ret)