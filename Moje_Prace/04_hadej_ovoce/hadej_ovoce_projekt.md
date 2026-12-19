# Hádej ovoce

## Cíl projektu
Jednoduchá textová hra v Pythonu. Program náhodně vybere jedno ovoce ze seznamu a hráč hádá, dokud se netrefí.

## User Guide
- **Spuštění:** Otevři `hadej_ovoce.py` ve VS Code a spusť ho, nebo v terminálu zadej `python Moje_Prace/04_hadej_ovoce/hadej_ovoce.py`.
- **Použití:** Piš názvy ovoce a potvrzuj klávesou Enter. Program ti řekne, jestli jsi se trefil, a na konci vypíše, na kolikátý pokus jsi to uhodl.

## Struktura programu
- `hadej_ovoce.py` – hlavní soubor hry.
- `vyber_ovoce()` – vybere náhodnou položku ze seznamu ovoce pomocí `random.choice()`.
- `hraj_hru()` – řídí průběh hádání ve smyčce `while True`, počítá pokusy a vyhodnocuje tip.
- `if __name__ == "__main__":` – spustí hru při přímém spuštění souboru.