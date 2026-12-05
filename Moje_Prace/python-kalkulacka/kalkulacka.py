def secti(a, b):
    # Vrátí součet dvou zadaných čísel
    vysledek = a + b
    return vysledek
# Načte dvě celá čísla od uživatele
cislo1 = int(input("Zadej první číslo: "))
cislo2 = int(input("Zadej druhé číslo: "))

soucet = secti(cislo1, cislo2)
print("Výsledek je:", soucet)