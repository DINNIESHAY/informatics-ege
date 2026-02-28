for n in range(2, 10): #ПЕРЕБОР С ДВОЙКИ!!!
    ch = 67
    res = ''
    while ch > 0:
        res = str(ch % n) + res
        ch //= n
    if res[-1] == '1' and len(res) == 4:
        print(n)