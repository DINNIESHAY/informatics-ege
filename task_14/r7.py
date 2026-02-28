for n in range(2, 100):
    x = 30
    x_N = ''
    while x > 0:
        x_N += str(x % n)
        x //= n
    x_N = x_N[::-1]
    if len(x_N) == 3:
        print(n)
        break