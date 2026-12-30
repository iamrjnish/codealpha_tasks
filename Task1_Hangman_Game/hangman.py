"""
CodeAlpha Python Programming Internship - Task 1: Hangman Game

A simple text-based Hangman game where the player guesses a word
one letter at a time with a maximum of 6 incorrect guesses.
"""

import random

# 5 predefined words
WORDS = ["python", "coding", "laptop", "guitar", "planet"]

MAX_INCORRECT_GUESSES = 6

HANGMAN_STAGES = [
    """
       +---+
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """,
]


def display_game_state(secret_word, guessed_letters, incorrect_guesses):
    """Display the current hangman figure, masked word, and guess info."""
    print(HANGMAN_STAGES[incorrect_guesses])
    masked_word = " ".join(
        letter if letter in guessed_letters else "_" for letter in secret_word
    )
    print(f"Word: {masked_word}")
    print(f"Incorrect guesses left: {MAX_INCORRECT_GUESSES - incorrect_guesses}")
    if guessed_letters:
        print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")
    print()


def play_hangman():
    """Run one round of the Hangman game."""
    secret_word = random.choice(WORDS)
    guessed_letters = []
    incorrect_guesses = 0

    print("=== Welcome to Hangman! ===")
    print(f"Guess the word one letter at a time. You have {MAX_INCORRECT_GUESSES} wrong tries.")

    while incorrect_guesses < MAX_INCORRECT_GUESSES:
        display_game_state(secret_word, guessed_letters, incorrect_guesses)

        # Check win condition
        if all(letter in guessed_letters for letter in secret_word):
            print(f"Congratulations! You guessed the word: '{secret_word}'")
            return

        guess = input("Enter a single letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter exactly one alphabet letter (a-z).\n")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.\n")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print(f"Good job! '{guess}' is in the word.\n")
        else:
            incorrect_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.\n")

    # Loss condition
    display_game_state(secret_word, guessed_letters, incorrect_guesses)
    print(f"Game Over! The word was: '{secret_word}'")


def main():
    while True:
        play_hangman()
        again = input("\nDo you want to play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing Hangman! Goodbye.")
            break
        print()


if __name__ == "__main__":
    main()
