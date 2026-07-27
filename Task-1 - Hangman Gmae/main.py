import random


words = ["python", "apple", "orange", "alpha",  "computer", "school", "coding", "hangman", "programming", "developer", "keyboard", "algorithm"]


word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_attempts = 6

print("=== Welcome to Hangman ===")

while incorrect_guesses < max_attempts:
    # Display the word with blanks
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check if the player has guessed the word
    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word:", word)
        break

    # Take user input
    guess = input("Guess a letter: ").lower()

    # Check if the letter is in the word
    if guess in word:
        print("✅ Correct guess!")
        guessed_letters.append(guess)
    else:
        print("❌ Wrong guess!")
        incorrect_guesses += 1
        print("Attempts left:", max_attempts - incorrect_guesses)

# If all attempts are used
if incorrect_guesses == max_attempts:
    print("\n💀 Game Over!")
    print("The word was:", word)
