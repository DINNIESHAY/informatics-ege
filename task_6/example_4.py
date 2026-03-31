from turtle import *

screensize(2000, 2000)
tracer(0)
m = 50

left(90)
pendown()

for i in range(7):
    right(90)
    forward(4 * m)
    for j in range(2):
        left(90)
        forward(4 * m)
left(10)
for i in range(7):
    right(90)
    forward(4 * m)
    for j in range(2):
        left(90)
        forward(4 * m)

penup()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * m, y * m)
        dot(3)
done()