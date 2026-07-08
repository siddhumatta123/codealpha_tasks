import random

words = ["fruit", "dog", "computer", "school", "mobile"]

secret_word = random.choice(words)

display = []
for letter in secret_word:
    display.append("_")

lives = 6
game_over = False
guessed_letters = []

print("Welcome to Hangman Game!")

while not game_over:

    print("\nWord:", " ".join(display))

    
    guess = input("Guess a letter: ").lower()

    
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet.")
        continue

    
    if guess in guessed_letters:
        print("You already guessed this letter.")
        continue

    guessed_letters.append(guess)

    found = False

   
    for position in range(len(secret_word)):
        if secret_word[position] == guess:
            display[position] = guess
            found = True

   
    if not found:
        lives -= 1
        print("Wrong Guess!")
        print("Lives left:", lives)

  
    if "_" not in display:
        print("\nWord:", " ".join(display))
        print("You Won!")
        game_over = True

  
    if lives == 0:
        print("\nGame Over!")
        print("The word was:", secret_word)
        game_over = True

print("Thank you!")