def convert_to_base(n, base):
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    result = ""

    while n > 0:
        result = digits[n % base] + result
        n //= base

    return result
