import random
words = ["apple", "banana", "cherry", "grape", "orange"]

word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_wrong_guesses = 6

print("Welcome to Hangman!")
print("Guess the word,one letter at a time")

def display_word():
    return " ".join([letter if letter in guessed_letters else "_" for letter in word])
while wrong_guesses < max_wrong_guesses:
    print("\nWord:", display_word())
    guess = input("Enter a letter: ").lower()
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only a single letter.")
        continue
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)
    if guess in word:
        print("Good guess!")
        if all(letter in guessed_letters for letter in word):
           print("\nCongratulations! You guessed the word:", word)
           break
    else:
        wrong_guesses += 1
        print("Wrong guess! ({}/{}) wrong".format(wrong_guesses, max_wrong_guesses))


else:
    print("\nGame Over! The word was:", word)
