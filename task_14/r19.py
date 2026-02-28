for x in range(10):
    f1 = 1 * x ** 2 + 2 * x + 1 + 1
    f2 = 1 * 7 ** 2 + 0 * 7 + 1
    if f1 == f2:
        res = ''
        while x > 0:
            res = str(x % 3) + res
            x //= 3
        print(res)