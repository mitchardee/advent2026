from collections import Counter, defaultdict
from functools import cache, reduce
from itertools import product
from math import inf, prod
from operator import mul


lines = [int(x.strip()) for x in open("input.txt").readlines()]

c = Counter(lines)

print(c.most_common(3))
print(prod(x for x, _ in c.most_common(3)))