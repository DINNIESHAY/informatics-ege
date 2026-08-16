def f(x):
    R = 12 <= x <= 31
    Q = 6 <= x <= 15
    P = 17 <= x <= 23
    A = x in a
    return ((A or P) or (Q <= R))

a = [] # Берем пустой промежуток
for x in range(1, 100):
    if f(x) == 0:
        a.append(x)
print(a)

# Длина 12 - 6