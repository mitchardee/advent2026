from collections import Counter, defaultdict
from math import prod


line = open("input.txt").readline().strip()

pos = 'roygbv'
trans = defaultdict(dict)

for i in range(6):
    for j in range(6):
        trans[pos[i]][pos[j]] = (j - i) % 6 + (6 if j == i else 0)

p = 'r'
ret = 0

for c in line:
    ret += trans[p][c]
    p = c

print(ret)