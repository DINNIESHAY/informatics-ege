def Del(n, m):
    return n % m == 0

for A in range(1, 10_000):
    A_podoshel = True
    for x in range(1, 10_000):
        if ((not(Del(x, A))) <= ((not(Del(x, 18))) or (not(Del(x, 42))))) == 0:
            A_podoshel = False
            break
    if A_podoshel == True: # нужно чтобы условие сработало на всех-всех x
        print(A)