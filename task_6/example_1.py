from turtle import *

# Настраиваем экран и прорисовку
screensize(2000, 2000)
tracer(0)
m = 50 # масштаб

left(90) # направляем голову вдоль положительного направления оси ординат
pendown() # опускаем перо

# Пишем алгоритм
for i in range(3):
    forward(5 * m)
    left(120)

# Рисуем сетку
penup()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * m, y * m) # Не забываем про масштаб
        dot(3)
done()

