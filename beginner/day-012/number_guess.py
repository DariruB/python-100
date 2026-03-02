import random

def choose_random_number():
    print('I am thinking of a number between 1 and 100.')
    return random.randint(1, 100)

def difficulty():
    level = input("Choose a difficulty. Type 'easy' or 'hard': ")
    if level == 'easy':
        return 10
    else:        
        return 5
    
print('Welcome to the Number Guessing Game!')

while True:
    number_to_guess = choose_random_number()
    attemts = difficulty()
    print(f'You have {attemts} attempts remaining to guess the number.')
    while attemts > 0:
        user_guess = int(input('Make a guess: '))
        if user_guess > number_to_guess:
            print('Too high.')
        elif user_guess < number_to_guess:
            print('Too low.')
        else:
            print(f'You got it! The answer was {number_to_guess}.')
            break
        attemts -= 1
        if attemts == 0:
            print("You've run out of guesses, you lose.")
    continue_game = input("Do you want to play again? Type 'y' or 'n': ")
    if continue_game == 'y':
        continue
    else:
        print('Goodbye')
        break