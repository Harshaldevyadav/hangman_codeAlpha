import random
words = ["apple","python","mango","school","coding"]

word = random.choice(words)
guessed = []
wrong = 0
max_wrong = 6

print("welcome to the game!")
while wrong < max_wrong:
    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "
    print ("\nWord:",display)
    if "_" not in display:
        print ("Congratulations! You won!")
        break
    guess = input("Guess a letter:").lower()
    if len(guess) != 1 or not guess.isalpha():
       print("Enter only one letter!")
       continue
    if guess in guessed:
       print("You already guessed this letter!")
       continue
    guessed.append(guess)
    if guess in word:
       print("Corret guess!")
    else:
        wrong += 1
        print("Wrong guess! Attempts left:", max_wrong  - wrong)
    if wrong == max_wrong:
        print("Game over! The word was:",word)        