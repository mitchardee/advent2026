from collections import defaultdict
from copy import copy
from functools import cache
from math import ceil, sqrt


lines = [x.strip().split() for x in open("input.txt").readlines()]
seed = lines[0][-1]
sL = len(seed)
l = int(lines[1][-1]) - 1 + 100000000000000
r = l + int(lines[2][-1])

def ithChar(i):
    if i < sL:
        return seed[i]
    grpGuess = ceil(sqrt(2 * (i - sL)))

    while (grpGuess ** 2 - grpGuess) // 2 + sL > i:
        grpGuess -= 1
    while (grpGuess ** 2 + grpGuess) // 2 + sL <= i:
        grpGuess += 1

    return ithChar((grpGuess ** 2 + 3 * grpGuess) // 2 + sL - i - 2)


for i in range(l, r):
    print(ithChar(i), end='')
