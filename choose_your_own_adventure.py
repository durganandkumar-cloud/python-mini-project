name = input("Type your name: ")
print("Welcome", name, "to this adventure!")

answer = input("You are on a dirt road, it has come to an end and you can go left or right."
               " Which way would you like to go?  ").lower()
if answer == "left":
    answer= input("You come to a river, you can walk around it or swin across? "
                  "Type walk to walk around and swim to swim across: ")
    if answer == "swim":
        print("you swam across and were eaten by an alligator ")
    elif answer == "walk":
        print("you walked for many miles, ran out of the water and you lost the game ")
    else:
        print("Sorry, you lose")


elif answer == "right":
    answer = input("you come to a bridge, it looks wobbly ,"
                   " do you want to cross it or head back(cross/back)?")
    if answer == "back":
        print(" You go back and lose")
    elif answer == "cross":
        answer = input("You cross the bridge and meet a stranger."
                       " Do you want to talk to them (yes/no)?")
        if answer == "yes":
            print("you talk to stranger and they give you gold. You WIN!")
        elif answer == "no":
            print("You ignore the stranger and they are offended and you lose.")
        else:
            print("Sorry, you lose")
else:
    print('Not a valid option. You lose')

print("Thank you for trying", name)