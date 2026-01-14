import random

words = ["python", "school", "computer", "program"]
word = random.choice(words)

guessed_letters = []
tries = 6

while tries > 0:
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter
        else:
            display_word += "_"

    print("Word:", display_word)

    if "_" not in display_word:
        print("You won!")
        break

    guess = input("Guess a letter: ").lower()

    if guess in word:
        guessed_letters.append(guess)
    else:
        tries -= 1
        print("Wrong guess! Attempts left:", tries)

if tries == 0:
    print("You lost! The word was:", word)
