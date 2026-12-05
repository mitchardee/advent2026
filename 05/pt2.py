lines = list(open("input.txt").readline().split())
lines = [x[1:-1] for x in lines]
# print(lines)

funcs = []
for i, x in enumerate(lines):
    if x == 'oct':
        funcs.append([lambda y, z0, z1: int(oct(y)[2:]), None, None])
    elif x == 'bksp':
        funcs.append([lambda y, z0, z1: int(str(y)[:-1] if y >= 10 else 0), None, None])
    elif x[0] == '*':
        z = int(x[1:])
        funcs.append([lambda y, z0, z1: z0 * y, z, None])
    elif x[0] == '/':
        z = int(x[1:])
        funcs.append([lambda y, z0, z1: y // z0, z, None])
    elif len(x) == 1:
        z = int(x)
        funcs.append([lambda y, z0, z1: y*10 + z0, z, None])
    else:
        z0, z1 = x[0], x[3]
        funcs.append([lambda y, z0, z1: int(str(y).replace(z0, z1)), z0, z1])


nums = {0}
allNums = {0}

while(nums):
    newNums = set()
    for x, z0, z1 in funcs:
        # print(x, z0, z1)
        for y in nums:
            r = x(y, z0, z1)
            if r < 10000 and r not in allNums:
                newNums.add(r)

    nums = newNums
    allNums |= nums

print(sum(allNums))