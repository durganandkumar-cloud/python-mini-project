import random

secret_number = random.randint(1,100)
attempts = 0

while True:
    try:
        guess = int(input("Guess a number between 1 and 100: "))

        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100")
            continue

        attempts =+ 1
        if guess == secret_number:
            print("Congratulations! You guessed the number!")
            print(f"You guessed the correct number: {secret_number}")
            print(f"You guessed it in {attempts} attempts.")
            break

        elif guess > secret_number:
            print("You guessed too high!")
        else:
            print("You guessed too low!")
    except ValueError:
        print("Please enter a number!")








