# КЕГЭ № 31510

def f(start, finish):
    if start > finish:
        return 0
    if start == finish:
        return 1

    s = str(start)
    if s[-2] < s[-2]:
        return f(start + 1, finish) + f(int(s[:-2] + s[-1] + s[-2]), finish)
    else:
        return f(start + 1, finish)


print(f(100, 141))