from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor('black')
screen.title('Pong Game')

listener = screen.listen()

paddle_user = Paddle(position=(350, 0))
paddle_computer = Paddle(position=(-350, 0))
ball = Ball()
scoreboard = Scoreboard()

screen.onkey(paddle_user.go_up, 'w')
screen.onkey(paddle_user.go_down, 's')

screen.onkey(paddle_computer.go_up, 'q')
screen.onkey(paddle_computer.go_down, 'a')

speed = 0.1

while True:
    time.sleep(speed)
    ball.move_right()
    if ball.check_collision_with_top_wall():
        ball.bounce()
    elif ball.check_collision_with_corner_wall():
       scoreboard.game_over()
       break
    elif ball.check_collision_with_paddle(paddle_user.user) or ball.check_collision_with_paddle(paddle_computer.user):
        ball.change_direction()
        scoreboard.increase_score()
        speed *= 0.9
    screen.update()

screen.exitonclick()