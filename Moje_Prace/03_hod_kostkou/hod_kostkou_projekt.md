# Hod kostkou

## Cíl projektu
Simulace hodů šestistěnnou kostkou. Program hodí kostkou tolikrát, kolikrát zadáš, vypíše jednotlivé hody i jejich součet a výsledek uloží do textového souboru `historie.txt`.

## User Guide
- **Spuštění:** Otevři `hod_kostkou.py` ve VS Code a klikni na tlačítko Play v pravém horním rohu, nebo v terminálu spusť `python Moje_Prace/03_hod_kostkou/hod_kostkou.py`.
- **Použití:** Zadáš počet hodů jako celé číslo větší než 0. Program vypíše hody, jejich součet a záznam připíše na konec souboru `historie.txt` ve stejné složce.

## Struktura programu
- `hod_kostkou.py` – hlavní soubor programu.
- `hod_kostkou(pocet)` – v cyklu `for` vygeneruje zadaný počet náhodných čísel od 1 do 6 a vrátí je jako seznam.
- `uloz_vysledek(hody)` – otevře `historie.txt` v režimu připisování (`"a"`) a zapíše nový řádek s hody a součtem.
- `if __name__ == "__main__":` – načte vstup od uživatele, zkontroluje, že je větší než 0, a spustí obě funkce.