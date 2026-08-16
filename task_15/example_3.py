# Способ 1
for A in range(1, 1000):
    A_podoshel = True
    for x in range(1, 1000):
        for y in range(1, 1000):
            if (((y + 5 * x != 31) or (A > x - 2)) and (A < y + 37)) == 0:
                A_podoshel = False
                break
        if A_podoshel == False:
            break
    if A_podoshel:
        print(A)
        break

# Способ 2
for A in range(1, 1000):
    if all((((y + 5 * x != 31) or (A > x - 2)) and (A < y + 37))
           for x in range(1, 1000) for y in range(1, 1000)):
        print(A)
        break