import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(player.move, "w")

while True:
    time.sleep(0.1)
    screen.update()
    car_manager.generate_car()
    car_manager.move_cars()
    if player.check_collision(car_manager.get_cars()):
         scoreboard.game_over()
         break
    if player.is_at_finish():
        player.go_to_start()
        car_manager.increase_speed()
        scoreboard.increase_level()

screen.exitonclick()