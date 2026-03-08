# Открываем файл с данными
file = open('9-264.txt')

count_rows = 0

for line in file:
    # Превращаем строку в список чисел
    row = list(map(int, line.split()))

    # Определяем минимальное число в строке
    min_val = min(row)
    min_count = row.count(min_val)

    # Условие 1: Минимальное должно встретиться 2 или 3 раза.
    # Остальные числа должны быть уникальны.
    condition1 = False
    if min_count == 2 or min_count == 3:
        # Убираем все вхождения минимального числа, чтобы проверить остальные
        others = [x for x in row if x != min_val]
        # Если все остальные числа уникальны, то размер их множества
        # равен их количеству
        if len(set(others)) == len(others):
            condition1 = True

    # Условие 2: Берем только неповторяющиеся числа в списке others
    max_other = max(others)
    min_other = min(others)

    # Сумма min и max из неповторяющихся
    sum_extremes = max_other + min_other

    # Сумма всех остальных неповторяющихся (за исключением max и min)
    sum_rest = sum(others) - max_other - min_other

    if sum_extremes > sum_rest and condition1 == True:
        count_rows += 1

print(count_rows)