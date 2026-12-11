# КЕГЭ № 20898
# Определите количество девятеричных пятизначных чисел, в записи которых ровно
# одна цифра 0, при этом никакая нечётная цифра не стоит рядом с цифрой 0.

def get_digits(number, base):
    digits = []
    while number > 0:
        digits.append(number % base)
        number //= base
    return digits[::-1]


count = 0

for number in range(9**4, 9**5):
    digits = get_digits(number, 9)
    if digits.count(0) != 1:
        continue

    neighbors = []

    for i in range(len(digits) - 1):
        if digits[i] == 0:
            neighbors.append(digits[i + 1])
        if digits[i + 1] == 0:
            neighbors.append(digits[i])

    nechet_neighbors = []
    for digit in neighbors:
        if digit in [1, 3, 5, 7]:
            nechet_neighbors.append(digit)

    if len(nechet_neighbors) == 0:
        count += 1

print(count)