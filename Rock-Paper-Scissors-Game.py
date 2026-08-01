import random

choices = ["rock", "paper", "scissors"]

computer= random.choice(choices)

while True:
    print("\nChoose an option:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    try:

        user_choice = int(input("Enter your choice (1-3): "))

        if user_choice not in [1,2,3]:
            print("Please enter a vali1d option")
            continue
        user = choices[user_choice - 1]

        if user == computer:
            print("It's a tie!")
        elif user == "rock" and computer == "scissors":
            print("You win!")

        elif user == "paper" and computer == "rock":
            print("You win!")
        elif user == "scissors" and computer == "paper":
            print("You win!")
        else:
            print("Computer win!")
    except ValueError:
        print("Please enter a valid option")


