# КЕГЭ № 18049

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