
def add(num1, num2):
    return num1 + num2
def sub(num1, num2):
    return num1 - num2
def mul(num1, num2):
    return num1 * num2
def div(num1, num2):
    if num2 == 0:
        return f"It is not possible to divide by zero!"
    else:
        return num1 / num2

while True:
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")

        choice = int(input("Enter your choice:"))

        if choice == 1:
            result= add(num1, num2)
            print(f"Answer: {result}")
        elif choice == 2:
            result = sub(num1, num2)
            print(f"Answer: {result}")

        elif choice == 3:
            result = mul(num1, num2)
            print(f"Answer: {result}")
        elif choice == 4:
            result= div(num1, num2)
            print(f"Answer: {result}")
        else:
            print("Please enter a valid choice!")


        continue_choice = input("Do you want to continue? (Y/N): ").lower()
        if continue_choice == "n":
            break
        elif continue_choice == "y":
            continue
        else:
            print("Invalid choice")
    except ValueError:
        print("That is not a valid choice!")



