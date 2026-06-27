secret_number = 7
attempts = 0

while(True):
    guess = int(input("Guess the number: "))
    attempts = attempts + 1

    if guess == secret_number:
        print("Correct Guess!")
        break
    else:
        print("Try Again")

print("Number of attempts =", attempts)
