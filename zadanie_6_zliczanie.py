tekst = input("Wpisz dowolny tekst: ")
statystyka = {}

for litera in tekst:
    # Ignorujemy spacje, żeby liczyć tylko znaki
    if litera != " ":
        if litera in statystyka:
            statystyka[litera] += 1
        else:
            statystyka[litera] = 1

print("Statystyka liter:")
for litera, ilosc in statystyka.items():
    print(f"Litera '{litera}' wystąpiła: {ilosc} razy")