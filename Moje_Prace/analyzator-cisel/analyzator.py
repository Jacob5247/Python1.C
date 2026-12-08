def get_even_numbers(numbers):
    # Vytvoříme prázdný seznam pro uložení nalezených sudých čísel.
    even_numbers = []

    # Projdeme všechna čísla ve vstupním seznamu a ověříme dělitelnost dvěma.
    for num in numbers:
        if num % 2 == 0:
            even_numbers.append(num)

    return even_numbers


# Hlavní spouštěcí blok programu
if __name__ == "__main__":
     data = [1, 4, 7, 10, 13, 16]
result = get_even_numbers(data)
print("Vstupní data:", data)
print("Sudá čísla:",  result)