import random

words = ["python", "apple", "tiger", "house", "water"]

word = random.choice(words)

guessed_letters = []

attempts = 6

print("Welcome to Hangman Game!")

while attempts > 0:

    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    if "_" not in display_word:
        print("🎉 You Won!")
        break

    guess = input("Guess a letter: ").lower()

    if guess in word:
        print("✅ Correct!")
        guessed_letters.append(guess)
    else:
        print("❌ Wrong!")
        attempts -= 1
        print("Remaining Attempts:", attempts)

if attempts == 0:
    print("💀 Game Over!")
    print("Word was:", word)