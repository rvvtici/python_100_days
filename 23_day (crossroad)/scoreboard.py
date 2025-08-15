from turtle import Turtle
FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.penup()
        self.color("black")
        self.goto(-290,260)
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        self.write("Score: {}". format(self.score), align = "left", font = FONT)

    def game_over(self):
        self.goto(0,0)
        self.write("GAME OVER", align = "center", font = FONT)

    def increase_scoreboard(self):
        self.score += 1
        self.clear()
        self.update_scoreboard()