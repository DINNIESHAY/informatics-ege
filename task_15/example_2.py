for A in range(1, 1000):
    for x in range(1, 1000):
        if ((x & 34 != 0) <= ((x & 41 == 0) <= (x & A != 0))) == 0:
            break
    else: # если break не было, то мы попадаем сюда
        print(A)