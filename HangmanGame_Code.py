# Student Name: SHAIK ABDUL FAMIM
# Student ID: CA/DF1/562313
# CodeAlpha Task-1: Simple Hangman Game

#Picks a random word from a list of 5 predefined words.
#The Player guess one letter at a time.
#The Player loses after 6 incorrect guesses. 

import random

WORDS = ["india", "unitedstates", "canada", "france", "japan"]
MAX_WRONG = 6


def display_word(word, guessed):
    #Return the word with unguessed letters shown as underscores. 5
    shown = ""
    for letter in word:
        if letter in guessed:
            shown += letter + " "
        else:
            shown += "_ "
    return shown.strip()


def play_game():
    word = random.choice(WORDS)
    guessed = []
    wrong_count = 0

    print("=== Welcome to Hangman! ===")
    print(f"The word has {len(word)} letters. You can make {MAX_WRONG} wrong guesses.\n")

    while wrong_count < MAX_WRONG:
        print("Word:", display_word(word, guessed))
        print("Guessed letters:", " ".join(sorted(guessed)) if guessed else "none")
        print(f"Wrong guesses left: {MAX_WRONG - wrong_count}")

        guess = input("Enter a letter: ").lower().strip()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter (a-z).\n")
            continue

        if guess in guessed:
            print("You already guessed that letter.\n")
            continue

        guessed.append(guess)

        if guess in word:
            print("Correct!\n")
        else:
            wrong_count += 1
            print("Wrong!\n")

        # Win check: every letter of the word has been guessed
        won = True
        for letter in word:
            if letter not in guessed:
                won = False
                break

        if won:
            print("Word:", display_word(word, guessed))
            print(f"Congratulations! You guessed the word: {word}")
            return

    print(f"Game over! You ran out of guesses. The word was: {word}")


def main():
    while True:
        play_game()
        again = input("\nPlay again? (y/n): ").lower().strip()
        if again != "y":
            print("Thanks for playing!")
            break
        print()


if __name__ == "__main__":
    main()