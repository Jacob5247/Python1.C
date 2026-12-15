from pathlib import Path
import random


def hod_kostkou(pocet):
    """Vytvoří seznam náhodných hodů kostkou (1 až 6)."""
    vysledky = []

    for _ in range(pocet):
        hod = random.randint(1, 6)
        vysledky.append(hod)

    return vysledky


def uloz_vysledek(hody):
    """Připíše výsledek hodů na konec souboru historie.txt ve stejné složce."""
    cesta_k_souboru = Path(__file__).parent / "historie.txt"

    with open(cesta_k_souboru, "a", encoding="utf-8") as soubor:
        soubor.write(f"Hody: {hody} | Součet: {sum(hody)}\n")


if __name__ == "__main__":
    pocet_hodu = int(input("Kolikrát chceš hodit kostkou? "))

    if pocet_hodu <= 0:
        print("Zadej prosím číslo větší než 0.")
    else:
        hody = hod_kostkou(pocet_hodu)
        print("Tvoje hody:", hody)
        print("Součet:", sum(hody))

        uloz_vysledek(hody)
        print("Výsledek byl uložen do historie.txt.")