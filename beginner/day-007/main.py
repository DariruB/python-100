# Day 7- Hangman
# Learning: Lists, string manipulation, loops

import random
import words

chosen_word = random.choice(words.words)
hidden_word = ["_" for _ in chosen_word]
lives = 6

while '_' in hidden_word and lives > 0:
    user_guess = input("Guess a letter: ").lower()
    if user_guess in chosen_word:
        for i in range(len(chosen_word)):
            if chosen_word[i] == user_guess:
                hidden_word[i] = user_guess
    else:
        lives -= 1
        print(f"Wrong guess. You have {lives} lives left.")
    
    if lives == 0:
        print(f"You lose! The word was '{chosen_word}'.")
        exit()
    print(" ".join(hidden_word))