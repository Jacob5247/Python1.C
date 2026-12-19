import random


def vyber_ovoce():
    """Vybere náhodné ovoce ze seznamu."""
    ovoce = [
        "jablko",
        "banán",
        "pomeranč",
        "jahoda",
        "hruška",
        "meloun",
        "kiwi",
        "broskev",
    ]
    return random.choice(ovoce)


def hraj_hru():
    """Spustí hru na hádání ovoce."""
    tajne_ovoce = vyber_ovoce()
    pokusy = 0

    print("Hádej, jaké ovoce mám na mysli!")
    print("Tipy mohou být třeba: jablko, banán, pomeranč, jahoda, hruška, meloun, kiwi, broskev.")

    while True:
        tip = input("Tvůj tip: ").strip().lower()
        pokusy += 1

        if tip == tajne_ovoce:
            print(f"Správně! Uhodl jsi to na {pokusy}. pokus.")
            break
        else:
            print("Vedle, zkus to znovu.")


if __name__ == "__main__":
    hraj_hru()