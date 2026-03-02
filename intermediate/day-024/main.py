from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor('black')
screen.title('Snake Game')
screen.tracer(0)

snake = Snake()
food = Food() 

listener = screen.listen()
screen.onkey(snake.snake_move_up, "w")
screen.onkey(snake.snake_move_down, "s")
screen.onkey(snake.snake_move_left, "a")
screen.onkey(snake.snake_move_right, "d")

scoreboard = Scoreboard()
while True:
    snake.snake_move()
    screen.update()
    time.sleep(0.1)
    if screen.onkey(screen.bye, "Escape"):
        break
        
    elif snake.snake[0].distance(food) < 15:
        food.refresh()
        scoreboard.increase_score()
        snake.extend()
        
    elif snake.check_collision_with_wall() or snake.check_collision_with_self():
        scoreboard.reset()
        snake.reset_snake()

    
screen.exitonclick()