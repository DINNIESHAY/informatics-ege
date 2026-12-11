# КЕГЭ № 21894
# Сколько существует десятичных четырёхзначных чисел, в которых все цифры
# различны и никакие две чётные или две нечётные цифры не стоят рядом?

def get_digits(number, base):
    digits = []
    while number > 0:
        digits.append(number % base)
        number //= base
    return digits[::-1]


count = 0

for number in range(1000, 10000):
    digits = get_digits(number, 10)

    repeats = [digits.count(digit) for digit in digits]

    same_chetnost = []
    for i in range(len(digits) - 1):
        if digits[i] % 2 == digits[i + 1] % 2:
            same_chetnost.append(True)

    if repeats == [1, 1, 1, 1] and True not in same_chetnost:
        count += 1

print(count)