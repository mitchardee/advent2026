from collections import Counter, defaultdict
from copy import copy
from functools import cache
import numpy as np

lines = list(x.strip().split() for x in open("input.txt").readlines())
info = defaultdict(list)
for x in lines:
    info[x[0]].append(x[1:])

allItems = set(info.keys())
for x, y in info.items():
    for xInfo in y:
        if xInfo[2] == 'from':
            allItems.add(xInfo[-1])
        if xInfo[1] == 'between':
            allItems |= {xInfo[2], xInfo[-1]}


n = len(allItems)
sToI = {s : i for i, s in enumerate(allItems)}


A = []
b = []
for x in allItems:
    i = sToI[x]
    for y in info[x]:
        A.append([0] * n)
        b.append(0)
        if y[1] == 'at':
            x0, y0 = y[-1].split(',')
            A[-1][i] = 1
            b[-1] = int(x0) + 1j * int(y0)
        elif y[2] == 'from':
            x0, y0 = y[1].split(',')
            j = sToI[y[-1]]
            A[-1][i] = 1
            A[-1][j] = -1
            b[-1] = int(x0) + 1j * int(y0)
        elif y[1] == 'between':
            j = sToI[y[2]]
            k = sToI[y[-1]]
            A[-1][i] = 2
            A[-1][j] = -1
            A[-1][k] = -1
        else:
            print("MAJOR PROBLEM:", x, y)

A = np.array(A)
b = np.array(b)
w = np.linalg.lstsq(A, b)
print(np.round(w[0][sToI['X']]))
