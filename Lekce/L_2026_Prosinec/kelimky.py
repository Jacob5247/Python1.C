"""
Zadejte obsah levého kelímku: malinovka
Zadejte obsah pravého kelímku: kofola

Před výměnou: levy_kelimek='malinovka', pravy_kelimek='kofola'
Po výměně:    levy_kelimek='kofola', pravy_kelimek='malinovka'
V levém kelímku je nyní kofola a v pravém malinovka.

"""
# Načtení vstupů od uživatele
levy_kelimek = input("Zadejte obsah levého kelímku: ")
pravy_kelimek = input("Zadejte obsah pravého kelímku: ")

# Výpis stavu před výměnou
print(f"Před výměnou: levy_kelimek='{levy_kelimek}', pravy_kelimek='{pravy_kelimek}'")

# Prohození hodnot (výměna obsahu kelímků)
levy_kelimek, pravy_kelimek = pravy_kelimek, levy_kelimek

# Výpis stavu po výměně
print(f"Po výměně: levy_kelimek='{levy_kelimek}', pravy_kelimek='{pravy_kelimek}'")
print(f"V levém kelímku je nyní {levy_kelimek} a v pravém {pravy_kelimek}.")
