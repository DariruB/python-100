import turtle as t
import random

screen = t.Screen()
screen.setup(width=500, height=400)


user_bet = screen.textinput(title='Welcome to the turtle race. Make a bet!', 
            prompt='Which turtle will win the race? Enter a color: ')

colors = ['red', 'yellow', 'green', 'blue', 'orange', 'purple']
turtels = {}
winner = None

for color in colors:
    turtels[color] = t.Turtle(shape='turtle')
    turtels[color].color(color)
    turtels[color].penup()
    turtels[color].goto(x=-230, y=100 - colors.index(color) * 50)

def move_turtles():
    for turtle in turtels.values():
        turtle.forward(random.randint(0, 10))
        
while True:
    move_turtles()
    for color, turtle in turtels.items():
        if turtle.xcor() > 240:
            winner = color
            break
    if winner:
        break

if winner == user_bet:
    print(f'Congratulations! The {winner} turtle won the race!')
else:
    print(f'Sorry, the {winner} turtle won the race.')

screen.exitonclick()