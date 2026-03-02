from turtle import Turtle

SCORE_FILE = 'C:\\Users\\A73913507\\VSCodeProjects\\python-100\\intermediate\\day-024\\snake_game_high_score.txt'

class Scoreboard(Turtle):
    def __init__(self,):
        super().__init__()
        self.color('white')
        self.penup()
        self.goto(0, 260)
        self.score = 0
        self.high_score = self.read_score_file()
        self.update_scoreboard()
        
        
    def update_scoreboard(self):
        self.clear()
        self.write(f"Score: {self.score} High Score: {self.high_score}", align="center", font=("Arial", 24, "normal"))
    
    def increase_score(self):
        self.score += 1
        self.update_scoreboard()
        
    # def game_over(self):
    #     self.goto(0,0)
    #     self.write('GAME OVER', align='center', font=('Arial', 24, 'normal'))
    
    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            self.update_score_file()
        self.score = 0
        self.update_scoreboard()
        
    def update_score_file(self):
        with open(SCORE_FILE, mode='w') as file:
            file.write(str(self.high_score))
    
    def read_score_file(self):
        try:
            with open(SCORE_FILE, mode='r') as file:
                content = file.read().strip()
                return int(content) if content else 0
        except FileNotFoundError:
            with open(SCORE_FILE, mode='w') as file:
                file.write('0')
            return 0

        
            