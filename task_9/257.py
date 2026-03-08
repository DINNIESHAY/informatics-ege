# Открываем файл с данными (предварительно сохраненный как .txt или .csv)
file = open('9-257.txt')

# Переменная для хранения итоговой суммы
answer = 0

for line in file:
    # Преобразуем строку в список целых чисел
    row = [int(x) for x in line.split()]

    # Условие 1: Строгое убывание
    # Каждое следующее число должно быть меньше предыдущего
    is_descending = True
    for i in range(len(row) - 1):
        if not (row[i] > row[i + 1]):
            is_descending = False
            break

    if is_descending:
        # Условие 2: Сравнение средних арифметических
        # Находим максимум и минимум
        max_val = max(row)
        min_val = min(row)

        # Среднее арифметическое экстремумов
        avg_extremes = (max_val + min_val) / 2

        # Находим остальные 5 чисел (убираем один максимум и один минимум)
        # В случае убывающей последовательности это все числа между первым и последним
        other_numbers = row[1:-1]
        avg_others = sum(other_numbers) / len(other_numbers)

        if avg_extremes > avg_others:
            # Нам нужна сумма чисел в строке с НАИМЕНЬШИМ номером
            # Как только нашли первую подходящую строку, сохраняем сумму и выходим
            answer = sum(row)
            break

# Выводим результат
print(answer)