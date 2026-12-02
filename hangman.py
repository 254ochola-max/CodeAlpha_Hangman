import random

WORDS = ["python", "internship", "developer", "variable", "function"]
MAX_WRONG = 6

def play():
    word = random.choice(WORDS)
    guessed = []
    wrong = 0

    print("Welcome to Hangman!")
    while wrong < MAX_WRONG:
        display = " ".join(c if c in guessed else "_" for c in word)
        print(f"\nWord: {display}")
        print(f"Wrong guesses left: {MAX_WRONG - wrong}")

        if "_" not in display:
            print("You won! 🎉")
            return

        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
        elif guess in guessed:
            print("You already guessed that.")
        elif guess in word:
            guessed.append(guess)
            print("Good guess!")
        else:
            guessed.append(guess)
            wrong += 1
            print("Wrong!")

    print(f"\nGame over! The word was '{word}'.")

if __name__ == "__main__":
    play()
