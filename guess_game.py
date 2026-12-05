import random

secret_number = random.randint(1, 100)
guess_count = 0

print("I'm thinking of a number between 1 and 100.")

while True:
    guess = int(input("Guess the number: "))
    guess_count += 1

    if guess > secret_number:
        print("Lower number please!")
    elif guess < secret_number:
        print("Higher number please!")
    else:
        print(f"Correct! You guessed the number in {guess_count} guesses.")
        break
