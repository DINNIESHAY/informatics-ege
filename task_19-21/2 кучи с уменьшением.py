# КЕГЭ № 31365

def moves(heaps):
    first, second = heaps
    options = []

    if first >= 2:
        options.append((first - 2, second))
    if second >= 2:
        options.append((first, second - 2))
    if first > 0:
        options.append((first // 3, second))
    if second > 0:
        options.append((first, second // 3))

    return options


def win1(heaps):
    return sum(heaps) > 47 and any(sum(after) <= 47 for after in moves(heaps))

def lose1(heaps):
    return sum(heaps) > 47 and all(win1(after) for after in moves(heaps))

def win2(heaps):
    return (
        sum(heaps) > 47
        and not win1(heaps)
        and any(lose1(after) for after in moves(heaps))
    )


answer19 = []
answer20 = []
answer21 = []

for start in range(32, 3888):
    heaps = (16, start)

    if any(win1(after) for after in moves(heaps)):
        answer19.append(start)

    if win2(heaps):
        answer20.append(start)

    if not lose1(heaps) and all(win1(after) or win2(after) for after in moves(heaps)):
        answer21.append(start)

print(answer19)
print(answer20)
print(answer21)