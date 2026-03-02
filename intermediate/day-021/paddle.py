from turtle import Turtle

class Paddle(Turtle):
    
    def __init__(self, position):
        super().__init__()
        self.user = self.create_paddle()
        self.user.goto(position)

        
    def create_paddle(self):
        self.paddle = Turtle()
        self.paddle.shape('square')
        self.paddle.color('white')
        self.paddle.shapesize(stretch_wid=5, stretch_len=1)
        self.paddle.penup()
        return self.paddle
    
    def go_up(self):
        self.user.goto(self.user.xcor(), self.user.ycor() + 20)
        
    def go_down(self):
        self.user.goto(self.user.xcor(), self.user.ycor() - 20)