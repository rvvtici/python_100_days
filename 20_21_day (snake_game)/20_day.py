# from turtle import Screen, Turtle
# import time
# from snake import Snake

# screen = Screen()
# screen.setup(width=600, height=600)
# screen.bgcolor("black")
# screen.title("snake game")
# screen.tracer(0)

# x = 0 
# y = 0
# default_turtle_size = 20

# turtles = []

# for turtle in range(3):
#     turtle = Turtle()
#     turtle.shape("square")
#     turtle.color("white")
#     turtle.penup()
#     turtle.goto(x,y)
#     x -= default_turtle_size
#     turtles.append(turtle)


# game_is_on = True
# while game_is_on:
#     screen.update()
#     time.sleep(0.1)
#     for turtle_index in range(len(turtles) - 1, 0, -1): # segue o x,y da sucessora
#         new_x = turtles[turtle_index - 1].xcor()    
#         new_y = turtles[turtle_index - 1].ycor()
#         turtles[turtle_index].goto(new_x, new_y)
#     turtles[0].forward(20)
# screen.exitonclick()