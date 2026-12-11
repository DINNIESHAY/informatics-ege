# КЕГЭ № 28940

def moves(heap):
    return heap + 1, heap + 5, heap * 3

# Каждая функция смотрит на кучу глазами того, чья сейчас очередь

# Можно ли выиграть сразу? Есть ли хотя бы один выигрышный ход?
def win1(heap):
    return heap < 124 and any(after >= 124 for after in moves(heap))

# Выиграет ли соперник сразу после моего любого хода?
def lose1(heap):
    return heap < 124 and all(win1(after) for after in moves(heap))

# Могу ли я выиграть своим вторым ходом, если первым выиграть нельзя?
def win2(heap):
    return (
        heap < 124
        and not win1(heap)
        # Сразу мы выиграть не сможем, но мы можем сделать так, чтобы противник попал в проигрышную позицию
        and any(lose1(after) for after in moves(heap))
    )

answer19 = []
answer20 = []
answer21 = []

for s in range(1, 124):
    if lose1(s):
        answer19.append(s)

    if win2(s):
        answer20.append(s)

    if not lose1(s) and all(win1(after) or win2(after) for after in moves(s)):
        answer21.append(s)

print(answer19)
print(answer20)
print(answer21)