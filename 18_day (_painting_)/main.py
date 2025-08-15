# import colorgram
# import random

# colors = colorgram.extract("lgbt.jpg", 10)
# colors_in_rgb = []
# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     in_rgb = (r, g, b)
#     colors_in_rgb.append(in_rgb)
# print(colors_in_rgb)

import turtle as t
from turtle import Screen
import random

t.colormode(255)
colors = [(241, 219, 63), (92, 42, 118), (211, 38, 42), (48, 84, 146), (232, 132, 54), (110, 182, 68), (127, 76, 39), (112, 196, 211), (235, 161, 181), (254, 254, 250)]
timmy = t.Turtle()
timmy.penup()
timmy.speed("fastest")
timmy.hideturtle()

x = 0
y = -400

timmy.goto(x, y)

for i in range (24):
    y += 40
    x = -475
    for j in range (24):
        x += 40
        timmy.goto(x,y)
        timmy.dot(20, random.choice(colors))

screen = Screen()
screen.exitonclick()