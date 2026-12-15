import random

while True:
    secret_number = random.randint(1, 10)
    attempts = 3

    print("\nWelcome to Number Guessing Game!")

    while attempts > 0:
        guess = int(input("Guess a number (1-10): "))

        if guess == secret_number:
            print("You won!")
            break
        elif guess < secret_number:
            print("Too low!")
        else:
            print("Too high!")

        attempts -= 1
        print("Attempts left:", attempts)

    if attempts == 0:
        print("Game over!")
        print("Number was:", secret_number)

    play_again = input("Play again? (yes/no): ")

    if play_again.lower() != "yes":
        print("Thanks for playing!")
        break
