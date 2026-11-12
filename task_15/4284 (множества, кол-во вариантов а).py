# Определите количество возможных вариантов множества А.
p = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
q = {2, 4, 8, 10}
def f(x):
    Q = x in q
    A = x in a
    P = x in p
    return (Q <= A) and (A <= P)

from itertools import combinations

k = 0
for i in range(1, 11):
    for a in combinations(p, i):
        if all(f(x) == 1 for x in p):
            k += 1

print(k)