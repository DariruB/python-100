import turtle as t

john = t.Turtle()
john.shape("turtle")

screen = t.Screen()

def move_forward():
    john.forward(10)
   
def move_backward():
    john.backward(10)
    
def counter_clockwise():
    john.left(10)  
    
def clockwise():
    john.right(10) 
  
def clear():
    john.clear()
    john.penup()
    john.home()
    john.pendown()
    
screen.listen()    
screen.onkey(fun=move_forward, key="w")
screen.onkey(fun=move_backward, key="s")
screen.onkey(fun=counter_clockwise, key="a")    
screen.onkey(fun=clockwise, key="d")
screen.onkey(fun=clear, key="c")

screen.exitonclick()