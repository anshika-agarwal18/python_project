import random

choices = ["snake", "water", "gun"]

print("Snake, Water, Gun!")
print("Type snake, water, or gun. Type quit to stop.")

while True:
    player = input("\nYour choice: ").strip().lower()

    if player == "quit":
        print("Thanks for playing!")
        break

    if player not in choices:
        print("Please enter snake, water, gun, or quit.")
        continue

    computer = random.choice(choices)
    print(f"Computer chose: {computer}")

    if player == computer:
        print("It's a tie!")
    elif (
        (player == "snake" and computer == "water")
        or (player == "water" and computer == "gun")
        or (player == "gun" and computer == "snake")
    ):
        print("You win!")
    else:
        print("Computer wins!")
