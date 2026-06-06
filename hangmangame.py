import random

# List of predefined words
words = ["python", "apple", "computer", "cyber", "banana"]

# Select a random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Number of incorrect guesses allowed
attempts = 6

print("===== HANGMAN GAME =====")
print("Guess the word one letter at a time!")

while attempts > 0:
    display_word = ""

    # Show guessed letters and underscores
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check if the player has guessed the word
    if "_" not in display_word:
        print(" Congratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in word:
        print(" Correct guess!")
    else:
        attempts -= 1
        print(" Wrong guess!")
        print("Remaining attempts:", attempts)

# If player loses
if attempts == 0:
    print("\n Game Over!")
    print("The correct word was:", word)