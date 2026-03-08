f = open('9-269.txt')
ans = None

for line in f:
    a = list(map(int, line.split()))
    # Условие 1: 3 уникальных числа (3+2+1=6)
    if len(set(a)) == 3:
        # Находим число, которое повторяется 3 раза, и то, которое 2 раза
        repeats = [x for x in set(a) if a.count(x) >= 2]
        unique = [x for x in set(a) if a.count(x) == 1]

        if len(repeats) == 2 and len(unique) == 1:
            # Условие 2: неповторяющееся <= min из всех повторяющихся
            if unique[0] <= min(repeats):
                # Ищем наибольшее повторяющееся в строке с МИНИМАЛЬНЫМ номером
                # Поэтому берем самое первое совпадение и выходим из цикла
                ans = max(repeats)
                break

print(abs(ans))