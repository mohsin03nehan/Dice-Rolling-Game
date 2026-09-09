import random

print("🎲 Dice Rolling Game")
print("--------------------")

while True:
    # Roll two dice
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)

    # Display the results
    print(f"\nYou rolled: {die1} and {die2}")
    print(f"Total: {die1 + die2}")

    # Ask the user if they want to roll again
    choice = input("\nWould you like to roll again? (yes/no): ").lower()

    if choice != "yes":
        print("\nThanks for playing! Goodbye! 👋")
        break