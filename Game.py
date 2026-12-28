import random

secret = random.randint(1, 100)
print(secret)

guess = int(input("Guess a number (1-100): "))
print("Aapka guess:", guess)

if guess < secret:
    print("Too low")
elif guess > secret:
    print("Too high")
else:
    print("Correct!")