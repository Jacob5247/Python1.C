# Návod na použití

1. Spusťte skript v terminálu (`python nazev_souboru.py`).
2. Zadejte nejmenší a následně největší celé číslo rozsahu.
3. Program vypíše náhodné číslo z tohoto intervalu (nebo upozorní na chybu, pokud je první číslo větší).

## Technický popis struktury
* **Modul `random`:** Slouží ke generování náhodného čísla pomocí funkce `random.randint(od, do)`.
* **Vstup a podmínka:** Funkce `input()` načte meze od uživatele jako celá čísla (`int`). Podmínka `if/else` zkontroluje správnost rozsahu a vypíše výsledek do konzole.