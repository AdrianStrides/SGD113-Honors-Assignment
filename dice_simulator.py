"""
This dice simulator rolls one or more six-sided dice and displays each result,
the total, and whether the player rolls a winning total.
"""

import random


def roll_dice(number_of_dice):
    """Roll the requested number of six-sided dice and return the results."""
    rolls = []

    for _ in range(number_of_dice):
        rolls.append(random.randint(1, 6))

    return rolls


def play_one_round():
    """Run one round of the dice game."""
    print("\nRolling two dice...")
    rolls = roll_dice(2)

    for die_number, result in enumerate(rolls, start=1):
        print(f"Die {die_number}: {result}")

    total = sum(rolls)
    print(f"Total: {total}")

    if total == 12:
        print("You got doubles of six! Jackpot!")
    elif rolls[0] == rolls[1]:
        print("You rolled doubles!")
    elif total >= 9:
        print("You win this round!")
    else:
        print("You lose this round.")


def main():
    """Repeat the game until the player chooses to stop."""
    print("Welcome to the Dice Simulator!")

    while True:
        play_one_round()

        play_again = input("\nRoll again? (yes/no): ").strip().lower()

        if play_again != "yes":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
