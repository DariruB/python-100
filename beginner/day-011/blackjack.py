import random

cards = {'2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, 
         '8': 8, '9': 9, '10': 10, 'J': 10,
         'Q': 10, 'K': 10, 'A': 11}
user_cards = []
computer_cards = []
computer_decision = ['y', 'n']

def deal_card():
    card = random.choice(list(cards.keys()))
    return card

def define_winner(total_score_user, total_score_computer):
    print(f"Computer's final hand: {computer_cards}, final score: {total_score_computer}")
    print(f"Your final hand: {user_cards}, final score: {total_score_user}")
    if total_score_computer > 21:
        print("Computer went over 21. You win 😁")
    elif total_score_user > 21:
        print("You went over 21. You lose 😭")
    elif total_score_computer == total_score_user:
        print("It's a draw 🙃")
    elif total_score_computer > total_score_user:
        print("Computer wins 😤")
    else:
        print("You win 😁")

def blackjack():
        new_game = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ")
        if new_game == 'n':
            return False
            
        user_cards = [deal_card() for _ in range(2)]    
        computer_cards = [deal_card() for _ in range(2)]
        print(f"Your cards: {user_cards}, current score: {sum(cards[card] for card in user_cards)}")
        print(f"Computer's first card: {computer_cards[0]}")
        
        total_score_user = 0
        total_score_computer = 0
        
        decision_user = input("Type 'y' to get another card, type 'n' to pass: ")
        while True:
            #User turn
            total_score_user = sum(cards[card] for card in user_cards)
            if decision_user == 'y':
                user_cards.append(deal_card())
                total_score_user = sum(cards[card] for card in user_cards)
                print(f"Your cards: {user_cards}, current score: {total_score_user}")
                if total_score_user > 21:
                    break
                    
            #Computer turn
            decision_computer = random.choice(computer_decision)
            total_score_computer = sum(cards[card] for card in computer_cards)
            if decision_computer == 'y':
                computer_cards.append(deal_card())
                total_score_computer = sum(cards[card] for card in computer_cards)
                if total_score_computer > 21:
                    break 
                
            decision_user = input("Type 'y' to get another card, type 'n' to pass: ")

        return define_winner(total_score_user, total_score_computer)
               
while True:
    blackjack()