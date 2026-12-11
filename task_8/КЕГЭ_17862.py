# КЕГЭ № 17862
# Определите количество 12-ричных пятизначных чисел, в записи которых ровно одна
# цифра 7 и не более трёх цифр с числовым значением, превышающим 8.

def get_digits(number, base):
    digits = []
    while number > 0:
        digits.append(number % base)
        number //= base
    return digits[::-1]


count = 0

for number in range(12**4, 12**5):
    digits = get_digits(number, 12)

    large = []
    for digit in digits:
        if digit in [9, 10, 11]:
            large.append(digit)

    if digits.count(7) == 1 and len(large) <= 3:
        count += 1

print(count)