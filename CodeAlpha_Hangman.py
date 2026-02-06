import random

# Step 1: Word list
words = ["apple", "banana", "grapes", "orange", "mango"]

# Step 2: Choose random word
word = random.choice(words)

# Step 3: Create display
display = ["_"] * len(word)

# Step 4: Set attempts
attempts = 6
guessed_letters = []

print("Welcome to Hangman Game!")

# Step 5: Game loop
while attempts > 0 and "_" in display:
    print("\nWord:", " ".join(display))
    print("Wrong attempts left:", attempts)
    guess = input("Guess a letter: ").lower()

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Step 6: Check guess
    if guess in word:
        print("Good guess!")
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
    else:
        print("Wrong guess!")
        attempts -= 1

# Step 7: Result
if "_" not in display:
    print("\n🎉 Congratulations! You won!")
    print("The word was:", word)
else:
    print("\n❌ Game Over!")
    print("The word was:", word)
