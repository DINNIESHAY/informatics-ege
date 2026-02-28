for x in range(2, 50):
    res = ''
    n = 23
    while n > 0:
        res = str(n % x) + res
        n //= x
    if res[-1] == '2':
        print(x)