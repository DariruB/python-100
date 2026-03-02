import turtle
import data_processor
import scoreboard

screen = turtle.Screen()
screen.title('U.S. States Game')
image = 'intermediate\\day-025\\states_game\\blank_states_img.gif'
screen.addshape(image)
turtle.shape(image)

dot = turtle.Turtle()
dot.shape('circle')
dot.color('red')
dot.penup()

processor = data_processor.Proccessor()
scoreboard = scoreboard.Scoreboard()

while True:
    state, x , y = processor.get_random_state()
    dot.goto(x,y)
    print(state)
    answer_state = turtle.textinput(title='What is the name of this state?', prompt= 'This state is....?')
    if answer_state.title() == str(state).title():
        title = turtle.Turtle()
        title.hideturtle()
        title.penup()
        title.goto(x, y)
        title.write(state)
        scoreboard.update_score()
        continue
    else:
        processor.generate_result_csv()
        title.goto(0,0)
        title.write('GAME OVER', align='center', font=('Arial', 24, 'normal'))
        break


screen.exitonclick()