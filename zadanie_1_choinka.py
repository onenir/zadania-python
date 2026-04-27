n = int(input("Rysujemy choinkę, podaj ilość poziomów: "))

for i in range(n):
    print(" " * (n - i - 1) + "*" * (2 * i + 1))

wys_pnia = n // 3
szer_pnia = n // 5
if szer_pnia == 0: 
    szer_pnia = 1

for i in range(wys_pnia):
    print(" " * (n - (szer_pnia // 2) - 1) + "*" * szer_pnia)