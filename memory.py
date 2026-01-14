import random

numbers = [1, 2, 3]
random.shuffle(numbers)

print("Remember this order:")
print(numbers)

input("Press Enter when ready...")

random.shuffle(numbers)
print("Mixed order:")
print(numbers)

guess = input("Enter the original order (example: 1 2 3): ")
guess_list = list(map(int, guess.split()))

if guess_list == numbers:
    print("Correct!")
else:
    print("Wrong!")
