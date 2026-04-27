import random

wylosowana = random.randint(1, 100)
proby = 0
zgadnieto = False

print("Zgadnij liczbę z zakresu 1-100!")

while not zgadnieto:
    strzal = int(input("Podaj Twoją liczbę: "))
    proby += 1
    
    if strzal < wylosowana:
        print("Za mało!")
    elif strzal > wylosowana:
        print("Za dużo!")
    else:
        print(f"Brawo! Odgadłeś liczbę w {proby} próbach.")
        zgadnieto = True