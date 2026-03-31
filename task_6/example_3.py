from turtle import *

screensize(2000, 2000)
tracer(0)
m = 50

left(90)
pendown()

for i in range(10):
    forward(10 * m)
    right(80)
for i in range(10):
    forward(10 * m)
    left(80)

penup()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * m, y * m)
        dot(3)
done()