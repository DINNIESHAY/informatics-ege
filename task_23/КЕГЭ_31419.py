# КЕГЭ № 33419

def f(start, finish, countB):
    if start > finish or countB > 3:
        return 0
    if start == finish and countB == 3:
        return 1

    s = str(start)
    if s.count('1') >= 1:
        return f(start + 1, finish, countB) + f(int(s.replace('1', '3')), finish, countB + 1)
    else:
        return f(start + 1, finish, countB)


print(f(11, 94, 0))