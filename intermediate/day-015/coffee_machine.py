
import data

def turn_off():
    print('Turning off the coffee machine. Goodbye!')
    exit()
    
def report():
    print(f"Water: {data.current_resources['water']}ml")
    print(f"Milk: {data.current_resources['milk']}ml")
    print(f"Coffee: {data.current_resources['coffee']}g")
    print(f"Money: ${data.current_resources['money']}")
    
def if_resources_sufficient(order_ingredients: dict) -> bool:
    """
    Check if there are enough resources to make the drink.
    """
    for item in order_ingredients:
        if order_ingredients[item] > data.current_resources[item]:
            print(f"Sorry there is not enough {item}.")
            return False
    return True

def process_coins():
    print('Please insert coins.')
    quaters = int(input('How many quarters? '))
    dimes = int(input('How many dimes? '))
    nickles = int(input('How many nickles? '))
    pennies = int(input('How many pennies? '))
    total = quaters * 0.25 + dimes * 0.10 + nickles * 0.05 + pennies * 0.01
    return total

def is_transaction_successful(money_received, drink_cost):
    if money_received >= drink_cost:
        change = round(money_received - drink_cost, 2)
        print(f"Here is ${change} in change.")
        return True
    else:
        print("Sorry that's not enough money. Money refunded.")
        return False
    
def make_coffee(drink_name):
    for items in data.menu[drink_name]['ingredients']:
        data.current_resources[items] -= data.menu[drink_name]['ingredients'][items]
    data.current_resources['money'] += data.menu[drink_name]['cost']
    print(f"Here is your {drink_name}. Enjoy!")
        
def maintain_coffee_machine():
    print("Performing maintenance on the coffee machine...")
    data.current_resources['water'] = data.resources['water']
    data.current_resources['milk'] = data.resources['milk']
    data.current_resources['coffee'] = data.resources['coffee']
    print("Maintenance complete. Resources have been replenished.")
    
    
while True:
    choice = input('What would you like? (espresso/latte/cappuccino): ').lower()
    if choice == 'off':
        turn_off()
    elif choice == 'report':
        report()
    elif choice == 'maintain':
        maintain_coffee_machine()
    elif choice in data.menu:
        drink = data.menu[choice]
        if if_resources_sufficient(drink['ingredients']):
            payment = process_coins()
            if is_transaction_successful(payment, drink['cost']):
                make_coffee(choice)
