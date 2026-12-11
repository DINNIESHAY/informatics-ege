# КЕГЭ № 27281
# Сколько существует чисел, тринадцатеричная запись которых содержит пять цифр,
# причём среди них ровно одна цифра 0 и никакие две одинаковые цифры не стоят рядом?

def get_digits(number, base):
    digits = []
    while number > 0:
        digits.append(number % base)
        number //= base
    return digits[::-1]


count = 0

for number in range(13**4, 13**5):
    digits = get_digits(number, 13)

    equals = []
    for i in range(len(digits) - 1):
        if digits[i] == digits[i + 1]:
            equals.append(True)

    if digits.count(0) == 1 and True not in equals:
        count += 1

print(count)