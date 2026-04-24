# ✅
# TASK : Hangman Game 
# Goal: Create a simple text-based Hangman game where the player guesses a word one letter at a time. 
# Simplified Scope: 
# ● Use a small list of 5 predefined words (no need to use a file or API). 
# ● Limit incorrect guesses to 6. 
# ● Basic console input/output — no graphics or audio. 
# Key Concepts Used: random, while loop, if-else, strings, lists. 

print("--------------------------------")
print(" Simple Text-Based Hangman Game ")
print("--------------------------------")
import random as rd

# Step 1: Word list
word_list = ['junaid', 'jawad', 'zubair', 'ali', 'kashif']

# Step 2: Random word select (hidden)
random_word = rd.choice(word_list)

# Step 3: Create blanks (_ _ _)
new = ['_'] * len(random_word)

# Step 4: Chances
chances = 6

# Step 5: Already guessed letters
guessed_letters = []

print("Word:", " ".join(new))

# Step 6: Game loop
while chances > 0:

    user_input = input("Enter one character: ").lower()

    # check repeat input
    if user_input in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(user_input)

    found = False

    # Step 7: Check each letter
    for index in range(len(random_word)):
        if random_word[index] == user_input:
            new[index] = user_input
            found = True

    # Step 8: Wrong guess
    if not found:
        chances -= 1
        print("❌ Wrong guess!")

    # Step 9: Show progress
    print("Word:", " ".join(new))
    print("Chances left:", chances)

    # Step 10: Win condition
    if new == list(random_word):
        print("🎉 YOU WIN!")
        break

# Step 11: Lose condition
if chances == 0:
    print("💀 YOU LOSE! The word was:", random_word)
    

