import turtle

t = turtle.Turtle()
t.speed(0) # Najszybsza prędkość rysowania

n = int(input("Ile okręgów narysować? "))
promien = 100

for _ in range(n):
    t.circle(promien)
    t.left(360 / n)

turtle.done()