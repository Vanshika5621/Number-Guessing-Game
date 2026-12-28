import random

secret = random.randint(1, 100)
print(secret)   # testing ke liye

attempts = 0
max_attempts = 7

while attempts < max_attempts:
    try:
        guess = int(input("Guess a number (1-100): "))
    except ValueError:
        print("Please enter a number.")
        continue
    attempts += 1

    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high")
    else:
        print(f"Correct! You took {attempts} attempts.")
        break
else:
    print(f"Out of attempts. The number was {secret}.")