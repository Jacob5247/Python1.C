# Program pro výpis malé násobilky zadaného čísla

# Získání čísla od uživatele a převod z textu na celé číslo
cislo = int(input("Zadej celé číslo pro výpis násobilky: "))

print(f"Malá násobilka pro číslo {cislo}:")

# Smyčka projde čísla od 1 do 10 (11 už se nepočítá)
for nasobitel in range(1, 11):
    vysledek = cislo * nasobitel
    print(f"{cislo} x {nasobitel} = {vysledek}")