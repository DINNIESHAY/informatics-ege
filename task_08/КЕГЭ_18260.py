# КЕГЭ № 18260

def get_digits(number, base):
    digits = []
    while number > 0:
        digits.append(number % base)
        number //= base
    return digits[::-1]


count = 0

for number in range(12**5, 12**6):
    digits = get_digits(number, 12)

    chet = []
    for digit in digits:
        if digit in [0, 2, 4, 6, 8, 10]:
            chet.append(digit)

    if digits.count(11) == 1 and len(chet) == 3:
        count += 1

print(count)