# КЕГЭ № 27282
# Сколько существует чисел, тринадцатеричная запись которых содержит шесть цифр,
# причем среди них по крайней мере две цифры 0 и ровно две цифры с числовым
# значением, превышающим 9, причём стоящие рядом.

def get_digits(number, base):
    digits = []
    while number > 0:
        digits.append(number % base)
        number //= base
    return digits[::-1]


count = 0

for number in range(13**5, 13**6):
    digits = get_digits(number, 13)

    positions = []
    for i in range(len(digits)):
        if digits[i] in [10, 11, 12]:
            positions.append(i)

    if digits.count(0) >= 2 and len(positions) == 2:
        if positions[1] - positions[0] == 1:
            count += 1

print(count)