import random

# Zeptáme se uživatele na rozsah čísel
od = int(input("Zadej nejmenší číslo: "))
do = int(input("Zadej největší číslo: "))

# Kontrola, jestli první číslo není větší než druhé
if od > do:
    print("Chyba, první číslo musí být menší.")
else:
    # Vygenerování a vypsání náhodného čísla
    cislo = random.randint(od, do)
    print("Náhodné číslo je:", cislo)