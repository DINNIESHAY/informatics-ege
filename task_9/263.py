# Открываем файл с данными
file = open('9-263.txt')

# Счетчик подходящих строк
count = 0

for line in file:
    # Преобразуем строку в список целых чисел
    row = [int(x) for x in line.split()]

    # Условие 1: Одно число трижды, остальные 4 различны
    # Если в строке из 7 чисел одно встречается 3 раза, а 4 других - по 1 разу,
    # то всего в строке должно быть ровно 5 уникальных чисел.
    condition1 = False
    if len(set(row)) == 5:
        # Проверяем, что именно одно число встречается ровно 3 раза
        has_triple = False
        for x in row:
            if row.count(x) == 3:
                has_triple = True
        if has_triple:
            condition1 = True

    # Условие 2: Максимальное число строки встречается только 1 раз
    max_val = max(row)
    condition2 = (row.count(max_val) == 1)

    # Если оба условия выполнены, увеличиваем счетчик
    if condition1 and condition2:
        count += 1

# Выводим итоговое количество
print(count)