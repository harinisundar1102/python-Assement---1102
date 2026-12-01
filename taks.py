import math

num = float(input("Enter a number: "))

print("Square root:", math.sqrt(num))
print("Factorial:", math.factorial(int(num)))
print("Ceiling value:", math.ceil(num))
print("Floor value:", math.floor(num))

import random

num = random.randint(1, 50)

while True:
    guess = int(input("Guess the number: "))

    if guess > num:
        print("Too High")
    elif guess < num:
        print("Too Low")
    else:
        print("Correct! You guessed it.")
        break

from datetime import date

dob = input("Enter your date of birth (YYYY-MM-DD): ")

dob = date.fromisoformat(dob)

today = date.today()

age = today.year - dob.year

if (today.month, today.day) < (dob.month, dob.day):
    age -= 1

print("Date of Birth:", dob)
print("Your Age:", age, "years")