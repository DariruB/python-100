import turtle as t

class Snake:
    
    MOVE_DISTANCE = 20
    UP = 90
    DOWN = 270
    LEFT = 180
    RIGHT = 0
    
    def __init__(self):
        self.snake = []
        self.create_new_snake()

    def create_new_snake(self):
        for i in range(3):
            new_segment = self.create_piece_of_snake()
            new_segment.penup()
            new_segment.goto(-20 * i, 0)
            self.snake.append(new_segment)
            
    def create_piece_of_snake(self):
        snake = t.Turtle(shape="square")
        snake.color('white')
        snake.speed('normal')
        return snake
        
    def snake_move_manual(self):
        for segment in self.snake:
            segment.forward(20)
            
    def snake_move_up(self):
        if self.snake[0].heading() != self.DOWN:
            self.snake[0].setheading(self.UP)
        
    def snake_move_down(self):
        if self.snake[0].heading() != self.UP:
            self.snake[0].setheading(self.DOWN)
        
    def snake_move_left(self):
        if self.snake[0].heading() != self.RIGHT:
            self.snake[0].setheading(self.LEFT)
    
    def snake_move_right(self):
        if self.snake[0].heading() != self.LEFT:
            self.snake[0].setheading(self.RIGHT)
        
    def snake_move(self):
        for segment in range(len(self.snake)-1, 0, -1):
            new_x = self.snake[segment-1].xcor()
            new_y = self.snake[segment-1].ycor()
            self.snake[segment].goto(new_x, new_y)
        self.snake[0].forward(self.MOVE_DISTANCE)
        
    def extend(self):
        new_segment = self.create_piece_of_snake()
        new_segment.penup()
        new_segment.goto(self.snake[-1].position())
        self.snake.append(new_segment)
        
    def check_collision_with_wall(self):
        if self.snake[0].xcor() > 290 or self.snake[0].xcor() < -290 or self.snake[0].ycor() > 290 or self.snake[0].ycor() < -290:
            return True
        
    def check_collision_with_self(self):
        for segment in self.snake[1:]:
            if self.snake[0].distance(segment) < 10:
                return True
            
    def reset_snake(self):
        for piece in self.snake:
            piece.goto(1000,1000)
        self.snake.clear()
        self.create_new_snake()