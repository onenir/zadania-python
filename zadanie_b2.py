import turtle

t = turtle.Turtle()

# Osie
for i in range(4):
    t.forward(200)
    t.backward(200)
    t.left(90)

# Okrąg w punkcie 0,0
promien = int(input("Podaj promien okregu: "))
t.penup()
t.goto(0, -promien) # Przesuwamy sie w dol, zeby srodek byl w 0,0
t.pendown()
t.circle(promien)

turtle.done()