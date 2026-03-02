import random
from turtle import Turtle

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10

class CarManager(Turtle):
    def __init__(self):
        self.cars = []

    def generate_car(self):
        if random.randint(1,6) == 6:
            new_car = Turtle()
            new_car.shape("square")
            new_car.penup()
            new_car.shapesize(stretch_wid=1, stretch_len=2)
            new_car.color(random.choice(COLORS))
            new_car.goto(300, random.randint(-250, 250))
            new_car.speed = STARTING_MOVE_DISTANCE
            self.cars.append(new_car)
        
    def move_cars(self):
        for car in self.cars:
            car.backward(car.speed)
    
    def increase_speed(self):
        for car in self.cars:
            car.speed += STARTING_MOVE_DISTANCE
            
    def get_cars(self):
        return self.cars
            