f = 49 ** 7 + 7 ** 21 - 7
res = ''
while f > 0:
    res = str(f % 7) + res
    f //= 7
print(res.count('6'))