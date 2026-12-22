"""CodeAlpha Task 1: Text-based Hangman game."""

import random

WORDS = ["python", "coding", "program", "computer", "internet"]
MAX_INCORRECT = 6


def display_word(word, guessed):
    """Return the word with unguessed letters hidden, e.g. 'p _ t h _ n'."""
    return " ".join(letter if letter in guessed else "_" for letter in word)


def get_guess(guessed):
    """Ask the player for a single new letter."""
    while True:
        guess = input("Guess a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter (a-z).")
        elif guess in guessed:
            print("You already guessed that letter. Try another.")
        else:
            return guess


def play_game():
    word = random.choice(WORDS)
    guessed = []
    incorrect = 0

    print("\n=== HANGMAN ===")
    print(f"The word has {len(word)} letters. You can miss {MAX_INCORRECT} times.\n")

    while incorrect < MAX_INCORRECT:
        print("Word:", display_word(word, guessed))
        print("Guessed letters:", " ".join(sorted(guessed)) or "none")
        print(f"Incorrect guesses left: {MAX_INCORRECT - incorrect}")

        guess = get_guess(guessed)
        guessed.append(guess)

        if guess in word:
            print(f"Good job! '{guess}' is in the word.\n")
        else:
            incorrect += 1
            print(f"Sorry, '{guess}' is not in the word.\n")

        if all(letter in guessed for letter in word):
            print("Word:", display_word(word, guessed))
            print(f"Congratulations, you won! The word was '{word}'.")
            return

    print(f"Game over! You ran out of guesses. The word was '{word}'.")


def main():
    while True:
        play_game()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing. Goodbye!")
            break


if __name__ == "__main__":
    main()
