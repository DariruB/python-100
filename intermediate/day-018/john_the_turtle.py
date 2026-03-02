import turtle as t
from turtle import Screen
import random

john = t.Turtle()
screen = Screen()
john.shape("turtle")

# john.goto(100, 0)
# john.left(90)
# john.goto(100, 100)
# john.left(90)
# john.goto(0, 100)
# john.left(90)
# john.goto(0, 0)
# screen.exitonclick()

# for _ in range(50):
#     john.forward(10)
#     john.penup()
#     john.forward(10)
#     john.pendown()
# screen.exitonclick()

# import random
# pen_colors = ["red", "orange", "yellow", "green", "blue", "purple"]
# john.speed("fast")

# for i in range(3,10 + 1):
#     angle = 360 / i 
#     john.pencolor(random.choice(pen_colors))
#     for _ in range(i):
#         john.forward(100)
#         john.left(angle)
        
# screen.exitonclick()




# t.colormode(255)

# def random_color():
#     r = random.randint(0, 255)
#     g = random.randint(0, 255)
#     b = random.randint(0, 255)
#     return (r, g, b)

# john.speed('fast')
# x = 30
# commands = [lambda: john.forward(x),
#             lambda: john.backward(x), 
#             lambda: john.left(90), 
#             lambda: john.right(90)]

# for _ in range(200):
#     john.pencolor(random_color())
#     john.pensize(20)
#     command = random.choice(commands)
#     command()



# t.colormode(255)

# def random_color():
#     r = random.randint(0, 255)
#     g = random.randint(0, 255)
#     b = random.randint(0, 255)
#     return (r, g, b)

# john.speed('fastest')
# angle = 5
# for _ in range(0, 360 + 1, angle):
#     john.pencolor(random_color())
#     john.circle(100)
#     john.left(angle)

# screen.exitonclick()

import extract_rgb

def paint_dot():
        john.pendown()
        john.dot(20, random.choice(extract_rgb.rgb_colors))
        john.penup()
        john.forward(40)

def get_to_start():
    john.penup()
    john.setheading(225)
    john.forward(250)
    john.setheading(0)

def get_to_new_line():
    john.setheading(90)
    john.forward(40)
    john.setheading(180)
    john.forward(400)
    john.setheading(0)

t.colormode(255)
john.speed('fastest')
start = 0

get_to_start()

for _ in range(10):
    for _ in range(10):
        paint_dot()
    get_to_new_line()
    
screen.exitonclick()