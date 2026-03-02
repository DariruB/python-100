import os

def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    return a / b

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

def calculator():
    should_continue = True

    print("Welcome to the calculator!")        
    num1 = float(input("What's the first number? "))

    while should_continue:
        step = operations[str(input("Pick an operation: +, -, *, /: "))]
        num2 = float(input("What's the second number? "))
        result = step(num1, num2)
        print(f"{num1} {step.__name__} {num2} = {result}")

        choice = input(f"Type 'y' to continue calculating with {result}, or type 'n' to start a new calculation: ")
        if choice == 'y':
            num1 = result
        else:
            should_continue = False
            result = 0
            os.system('cls')
            calculator()
            
            
calculator()           