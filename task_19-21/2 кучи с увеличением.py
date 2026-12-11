# КЕГЭ № 31516

def moves(heaps):
    first, second = heaps
    return (
        (first + 4, second),
        (first, second + 4),
        (first * 2, second),
        (first, second * 2),
    )


def win1(heaps):
    return sum(heaps) < 133 and any(sum(after) >= 133 for after in moves(heaps))

def lose1(heaps):
    return sum(heaps) < 133 and all(win1(after) for after in moves(heaps))

def win2(heaps):
    return (
        sum(heaps) < 133
        and not win1(heaps)
        and any(lose1(after) for after in moves(heaps))
    )


answer19 = []
answer20 = []
answer21 = []

for s in range(1, 116):
    heaps = (17, s)

    if any(win1(after) for after in moves(heaps)):
        answer19.append(s)

    if win2(heaps):
        answer20.append(s)

    if not lose1(heaps) and all(win1(after) or win2(after) for after in moves(heaps)):
        answer21.append(s)

print(answer19)
print(answer20)
print(answer21)