#tutle graphics, tuples
# from turtle import Turtle, Screen
# import random

# if    import turtle
#       timmy = turtle.Turtle()
# if    import turtle as t
#       tim = t.Turtle()

# timmy = Turtle()
# timmy.shape("turtle")

# square
# for angle in range(4):
#     timmy.forward(100)
#     timmy.right(90)

# dashed lines
# for _ in range(25):
#     timmy.pendown()
#     timmy.forward(10)
#     timmy.penup()
#     timmy.forward(10)

# triangle, square, pentagon, hex, hept, oct, nona, deca
# colors = ["pink", "blue"]
# count = 0
# for times in range (3+4+5+6+7+8+9+10):
#     random_color = random.choice(colors)
#     steps = 75
#     if times == 0 or times == 3 or times == 3+4 or times == 3+4+5 or times == 3+4+5+6 or times == 3+4+5+6+7 or times == 3+4+5+6+7+8 or times == 3+4+5+6+7+8+9 or times == 3+4+5+6+7+8+9+10:
#         timmy.color(random_color)
#         if times == 0:
#             angle = 120
#         else:
#             count += 1
#             angle = 360/(3+count)
#     timmy.forward(steps)
#     timmy.right(angle)
    


# # triangle, square, pentagon, hex, hept, oct, nona, deca
# colours = ["pink", "deepskyblue"]

# def draw_shape(num_sides):
#     angle = 360/num_sides
#     for _ in range(num_sides):
#         timmy.forward(75)
#         timmy.right(angle)

# for i in range(3, 11):
#     timmy.color(random.choice(colours))
#     draw_shape(i)

import turtle as t
from turtle import Screen
import random

# timmy = t.Turtle()
# timmy.shape("turtle")
# t.colormode(255)
# #speedup, thickness lines
# steps = [15,30,45,60]
# angles = [0, 90, 180, 270]
# # colours = ["pink", "deepskyblue"]
# speed = "fastest"
# thickness = 10 #pensize
# def random_color():
#     r = random.randint(0,255)
#     g = random.randint(0,255)
#     b = random.randint(0,255)
#     random_color = (r, g, b)
#     return random_color
# timmy.speed(speed)
# timmy.pensize(thickness)
# for _  in range (0,200):
#     # timmy.color(random.choice(colours))
#     timmy.color(random_color())
#     timmy.right(random.choice(angles))
#     timmy.forward(random.choice(steps))
# screen = Screen()
# screen.exitonclick()

# # spiro
# timmy = t.Turtle()
# timmy.speed("fastest")
# t.colormode(255)
# def random_color():
#     r = random.randint(0,255)
#     g = random.randint(0,255)
#     b = random.randint(0,255)
#     random_color = (r, g, b)
#     return random_color
# def draw_spirograph(size_of_gap):
#     for _ in range (int(360/size_of_gap)):
#         # timmy.left(angle)
#         timmy.color(random_color())
#         timmy.circle(100)
#         current_heading = timmy.heading()
#         timmy.setheading(current_heading + size_of_gap)
# draw_spirograph(5)
# screen = Screen()
# screen.exitonclick()


timmy = t.Turtle()
timmy.speed("fastest")
t.colormode(255)
def random_color():
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)
    random_color = (r, g, b)
    return random_color


def draw_spirograph(size_of_gap):
    for _ in range (int(360/size_of_gap)):
        # timmy.left(angle)
        timmy.color(random_color())
        timmy.circle(100)
        current_heading = timmy.heading()
        timmy.setheading(current_heading + size_of_gap)

draw_spirograph(5)

screen = Screen()
screen.exitonclick()
