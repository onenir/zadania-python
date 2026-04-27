import turtle
import time

t = turtle.Turtle()
turtle.bgcolor("white")

# Kwadrat
t.color("red")
for _ in range(4):
    t.forward(100)
    t.left(90)

time.sleep(2)
t.clear()

# Ośmiobok
t.color("blue")
for _ in range(8):
    t.forward(30)
    t.left(45)

turtle.done()