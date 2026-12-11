# КЕГЭ № 18049
# Определите количество семизначных чисел, записанных в девятеричной системе
# счисления, учитывая, что числа не могут начинаться с цифр 2, 4 и 6 и не должны
# заканчиваться на тройку одинаковых цифр (например, на 000).

def get_digits(number, base):
    digits = []
    while number > 0:
        digits.append(number % base)
        number //= base
    return digits[::-1]


count = 0

for number in range(9**6, 9**7):
    digits = get_digits(number, 9)

    if digits[0] not in [2, 4, 6] and digits[-3:] != [digits[-1]] * 3:
        count += 1

print(count)