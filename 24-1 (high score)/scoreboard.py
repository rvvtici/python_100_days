from turtle import Turtle
ALIGNMENT = "center"
FONT = ("Courier", 20, "normal")

class Scoreboard(Turtle):
    
    def __init__(self):
        super().__init__()
        self.score = 0
        
        file = open("24 (high score)\data.txt", "r")
        highest_score = int(file.read())

        self.high_score = highest_score
        self.color("white")
        self.penup()
        self.goto(0, 270)
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(arg="Score: {} High score: {}".format(self.score, self.high_score), align=ALIGNMENT, font=FONT)

    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score

            file = open("24 (high score)\data.txt", "w")
            file.write(str(self.high_score))

        self.score = 0
        self.update_scoreboard()

    def increase_scoreboard(self):
        self.score += 1
        self.clear()
        self.update_scoreboard()