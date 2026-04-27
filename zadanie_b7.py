import turtle

t = turtle.Turtle()

n = int(input("Podaj liczbę boków: "))
dlugosc = int(input("Podaj długość boku: "))

kat = 360 / n

for _ in range(n):
    t.forward(dlugosc)
    t.left(kat)

turtle.done()