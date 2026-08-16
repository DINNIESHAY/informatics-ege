a = list(range(1, 100))

def f(x):
    Q = 8 <= x <= 17
    P = 3 <= x <= 11
    A = x in a
    return (A <= P) or Q

for x in range(1, 100):
    if (f(x)) == 0:
        a.remove(x)

print(a)

# Длина 17 - 3


