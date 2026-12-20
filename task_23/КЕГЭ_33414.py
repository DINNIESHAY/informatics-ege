# КЕГЭ № 33414

def f(start, finish, have35):
    if start > finish:
        return 0
    if start == finish and have35:
        return 1

    if start == 35:
        have35 = True

    s = str(start)
    if s.count('1') >= 1:
        return f(start + 1, finish, have35) + f(int(s.replace('1', '3')), finish, have35)
    else:
        return f(start + 1, finish, have35)


print(f(13, 72, False))