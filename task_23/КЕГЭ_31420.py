# КЕГЭ № 31420

def f(start, finish, last):
    if start > finish:
        return 0
    if start == finish:
        return 1

    s = str(start)
    result = 0

    if last != 'A':
        result += f(start + 1, finish,'A')

    if last != 'B':
        result += f(start + 3, finish,'B')

    if s.count('1') >= 1 and last != 'C':
        result += f(int(s.replace('1','3')), finish, 'C')

    return result


print(f(11,94,''))