liczba = int(input("Podaj liczbę dziesiętną: "))

if liczba == 0:
    wynik = "0"
else:
    wynik = ""
    temp = liczba
    while temp > 0:
        reszta = temp % 2
        wynik = str(reszta) + wynik
        temp = temp // 2

print(f"Liczba {liczba} binarnie to: {wynik}")