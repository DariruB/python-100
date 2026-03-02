import os

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

players = {}

wants_to_continue = True
while wants_to_continue:
    clear()
    player_name = input('What is your name?\n')
    bet_amount = input('How much would you like to bet?\n')
    print(f'Welcome {player_name}, you have bet ${bet_amount}.')
    players[player_name] = bet_amount
    user_input = input("Continue? (yes/no): ").lower()
    wants_to_continue = True if user_input == "yes" else False

for player, bet in players.items():
    print(f'{player} has bet ${bet}.')
    max_bet = max(players.values())
    if bet == max_bet:
        print(f'{player} wins with ${bet}!')
    