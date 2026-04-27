binarna = input("Podaj liczbę binarną: ")
dziesietna = 0
potega = 0

for cyfra in reversed(binarna):
    if cyfra == '1':
        dziesietna += 2 ** potega
    potega += 1

print(f"Liczba binarna {binarna} to dziesiętnie: {dziesietna}")