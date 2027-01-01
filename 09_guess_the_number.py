# A simple guess the number game.
import random
secret = random.randint(1,10)
tries = 0
guess_number = int(input("Guess the Secret Number between 1 to 10: "))
tries += 1
while guess_number != secret:
    if guess_number > secret:
        print("Too High")
    else:
        print("Too Low")
    guess_number = int(input("Guess again: "))
    tries += 1

print("You guessed it!")
if tries <= 1:
    print(f"It took you {tries} guess!")
else:
    print(f"It took you {tries} guesses!")