import random

word_list = ["aardvark", "baboon", "camel"]
chosen_word = random.choice(word_list)
print(chosen_word)

placeholder = ""
word_legnth = len(chosen_word)
for position in range(word_legnth):
    print("_", end=" ")
print(placeholder)

lives = word_legnth
game_over = False
correct_letters = []
while not game_over:
    guess = input("Guess letter: ").lower()

    if guess in correct_letters:
        print(f"You have entered the correct letter {guess}")
        continue

    if guess in chosen_word:
        correct_letters.append(guess)
    else:
        lives -= 1
        print(f"Number of remaining attempts : {lives}")
    display = ""

    for letter in chosen_word:
        if letter in correct_letters:
            display += letter
        else:
            display += "_"
    print(display)
    print(f"Number of remaining attempts : {lives}")

    if "_" not in display:
        game_over = True
        print("You win!")
    elif lives == 0:
        game_over = True
        print(f"Game over! Choosen word: {chosen_word}")
