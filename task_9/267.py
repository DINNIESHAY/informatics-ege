# Открываем файл
file = open('9-264.txt')

# Переменная-счётчик для итогового ответа
total_count = 0

for line in file:
    # Превращаем строку текста в список чисел
    row = list(map(int, line.split()))

    # Условие 1: Убывание
    is_descending = True
    for i in range(len(row) - 1):
        # Если хотя бы одно число НЕ больше следующего, условие нарушено
        if not (row[i] > row[i + 1]):
            is_descending = False
            break

    # Условие 2: Чётные < Нечётные
    even_count = 0
    odd_count = 0

    for x in row:
        if x % 2 == 0:
            even_count += 1
        else:
            odd_count += 1

    # Итоговая проверка
    if is_descending == True and even_count < odd_count:
        total_count += 1

print(total_count)