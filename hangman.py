import random

def hangman():
    word = random.choice(["India", "programming", "codealpha", "King", "hangman"]).lower()
    guessed, tries = [], 6

    print("🎯 Welcome to Hangman!")

    while tries > 0:
        display = " ".join([ch if ch in guessed else "_" for ch in word])
        print("Word:", display)

        if "_" not in display:
            print("🎉 You guessed it:", word)
            return

        guess = input("Enter a letter: ").lower()
        if len(guess) != 1 or not guess.isalpha() or guess in guessed:
            print("⚠️ Invalid or repeated guess\n")
            continue

        guessed.append(guess)
        if guess in word:
            print("✅ Correct\n")
        else:
            tries -= 1
            print(f"❌ Wrong! Attempts left: {tries}\n")

    print("💀 Game Over! The word was:", word)

hangman()
