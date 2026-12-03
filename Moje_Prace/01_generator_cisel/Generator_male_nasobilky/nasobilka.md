# Generátor malé násobilky

## User Guide (Návod pro uživatele)
1. Spusťte program v terminálu příkazem `python main.py`.
2. Zadejte libovolné celé číslo a stiskněte Enter.
3. Program vypíše násobilku od 1 do 10.

## Technický popis struktury
* `main.py` – Hlavní soubor programu. Načte vstup od uživatele pomocí funkce `input()`, převede jej na datový typ `int` a následně využívá cyklus `for` s funkcí `range(1, 11)` pro postupný výpočet a výpis násobků.