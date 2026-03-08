f = open('9-273.txt')
ans = 0

for line in f:
    a = list(map(int, line.split()))
    # Условие 1: 3 уникальных числа (3+3+1=7)
    if len(set(a)) == 3:
        repeats = [x for x in set(a) if a.count(x) == 3]
        unique = [x for x in set(a) if a.count(x) == 1]

        if len(repeats) == 2 and len(unique) == 1:
            # Условие 2: неповторяющееся <= min(повторяющихся)
            if unique[0] <= min(repeats):
                # Находим наибольшее из повторяющихся в этой строке
                ans = max(repeats)

print(abs(ans))