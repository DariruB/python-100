from turtle import Turtle

class Ball(Turtle):
    
    def __init__(self, shape = "classic", undobuffersize = 1000, visible = True):
        super().__init__(shape, undobuffersize, visible)
        self.color('white')
        self.shape('circle')
        self.shapesize(stretch_wid=1, stretch_len=1)
        self.penup()
        self.x_move = 10
        self.y_move = 10
        
    def move_right(self):
         self.goto(self.xcor() + self.x_move, self.ycor() + self.y_move)
         
    def move_left(self):
         self.goto(self.xcor() - self.x_move, self.ycor() + self.y_move)
         
    def bounce(self):
        self.y_move *= -1      
        
    def check_collision_with_top_wall(self):
        if self.ycor() > 280 or self.ycor() < -280:
            return True
    
    def check_collision_with_corner_wall(self):
        if self.xcor() > 350 or self.xcor() < -350:
            return True
        
    def check_collision_with_paddle(self, paddle):
        if self.distance(paddle) < 40 and (self.xcor() > 320 or self.xcor() < -320):
            return True
    
    def change_direction(self):
        self.x_move *= -1
        
        

        