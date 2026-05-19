import random

quess_number = random.randint(1, 100)
print("Quess number from 1 to 100")

while True:
    quess = int(input("Enter your number:"))

    if quess > quess_number:
        print("Too much. Try again!")

    elif quess < quess_number:
        print("Too little. Try again!")

    elif quess == quess_number:
        print(" Congratulations! You quessed it!")
        break

    else:
        print("Error")
