from turtle import *

screensize(2000, 2000)
tracer(0)
m = 50

left(90)
pendown()

for i in range (12):
    forward(4 * m)
    right(144)
    forward(4 * m)
    left(72)

penup()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * m, y * m)
        dot(3)
done()

