import random

guess_number = random.randint(1, 100)
attempts = 0

print("Guess the number from 1 to 100")

while True:
    try:
        guess = int(input("Enter your number: "))
        attempts += 1

        if guess < 1 or guess > 100:
            print("Please enter a number from 1 to 100")
            continue

        if guess > guess_number:
            print("Too high. Try again!")

        elif guess < guess_number:
            print("Too low. Try again!")

        else:
            print(f"Congratulations! You guessed it in {attempts} attempts!")
            break

    except ValueError:
        print("Please enter a valid number")

