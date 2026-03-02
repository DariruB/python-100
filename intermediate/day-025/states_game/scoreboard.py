from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color('black')
        self.penup()
        self.goto(0, 260)
        self.score = 0
        self.update_scoreboard()
        self.hideturtle()
        
    def update_scoreboard(self):
        self.clear()
        self.write(f"Score: {self.score} / 50", align="center", font=("Arial", 24, "normal"))
        
    def update_score(self):
        self.score += 1
        self.update_scoreboard()