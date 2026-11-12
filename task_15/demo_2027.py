def Del(n, m):
    return n % m == 0

for a in range(1000, 1, -1):
    for x in range(1, 1000):
        B = 70 <= x <= 90
        if (Del(x, a) or (not B or not(Del(x, 22)))) == False:
            break
    else:
        print(a)
        break
