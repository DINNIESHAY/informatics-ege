def Del(n,m):
    return n%m == 0
for A in range(1, 10_000):
    A_podoshel = True
    for x in range(1, 10_000):
        if (Del(x,33) <= ((not(Del(x,A)))<=(not(Del(x,242))))) == 0:
            A_podoshel = False
            break
    if A_podoshel == True:
        print(A)
