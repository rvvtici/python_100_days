from turtle import Turtle, Screen
import random

screen = Screen()
screen.setup(width=500, height=500)
user_bet = screen.textinput(title="Make your bet", prompt="Which turtle will win the race? Enter a color: ")
print("user bet: {}".format(user_bet))

colors = ["red", "yellow", "orange", "green", "blue", "purple"]
turtles = []

#start x and y
x = -225
y = -125

for turtle_index in range(6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[turtle_index])
    new_turtle.penup()
    new_turtle.goto(x, y)
    turtles.append(new_turtle)
    y += 50

if user_bet:
    is_race_on = True

while is_race_on:
    for turtle in turtles:
        if turtle.xcor() > 230:
            winning_color = (turtle.pencolor())
            is_race_on = False
            if winning_color == user_bet:
                print("You've won! The {} is the winner!".format(winning_color))
            else:
                print("You've lost... The {} is the winner.".format(winning_color))
        distance = random.randint(0,10)
        turtle.forward(distance)
screen.exitonclick()