import game_data
import random


def choose_random_account():
    return game_data.data.pop(random.randint(0, len(game_data.data) - 1))

def format_account(account):
    name = account['name']
    description = account['description']
    country = account['country']
    return f"{name}, a {description}, from {country}"

def check_answer(user_guess, a_followers, b_followers):
    right_answer = 'a' if a_followers > b_followers else 'b'
    if user_guess == right_answer:
        return True
    else:
        return False
    
    
print("Welcome to the Higher Lower Game!")
score = 0
account_a = choose_random_account()
while True:
    account_b = choose_random_account()
    print(f"Compare A: {format_account(account_a)}")
    print("vs")
    print(f"Compare B: {format_account(account_b)}")
    user_guess = input("Who has more followers? Type 'A' or 'B': ").lower()
    check_answer_result = check_answer(user_guess, account_a['follower_count'], 
                                       account_b['follower_count'])
    if check_answer_result:
        score += 1
        print(f"You're right! Current score: {score}.")
        account_a = account_b
    else:
        print(f"Sorry, that's wrong. Final score: {score}.")
        break