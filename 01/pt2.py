from collections import Counter, defaultdict
from functools import cache, reduce
from heapq import nsmallest
from itertools import product
from math import inf, prod
from operator import mul


lines = [int(x.strip()) for x in open("sample.txt").readlines()]

c = Counter(lines)

c2 = [(y, x) for x, y in c.items()]
print(nsmallest(3, c2))
print(prod(x for _, x in nsmallest(3, c2)))