import random


def roll_dice(count):
    # Provedeme zadaný počet hodů šestistěnnou kostkou.
    for i in range(count):
        number = random.randint(1, 6)
        print(f"Hod {i + 1}: padlo číslo {number}")


# Spustíme 5 hodů kostkou
roll_dice(5)
