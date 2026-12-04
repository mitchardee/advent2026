from collections import Counter, defaultdict
from functools import cache, reduce
from itertools import combinations, product
from math import inf, prod
from operator import mul


lines = [x.strip() for x in open("input.txt").readlines()]

def minIns(line):
    n = len(line)
    for i in range(1, n):
        if(all(len(set(line[j : n : i]) - {'?'}) < 2 for j in range(i))):
            return i

    return n


print(sum(minIns(line) for line in lines))