# orientação a objetos
# classe : waiter
# objeto : henry, beth 

# object = Class()
# car = CarBlueprint()


# import another_module
# print(another_module.another_variable)


# #https://docs.python.org/3/library/turtle.html
# from turtle import Turtle, Screen
# import random
# timmy = Turtle()
# print(timmy)
# timmy.shape("turtle")
# timmy.color("green")
# list_colors = ["blue", "black", "green", "yellow", "purple"]
# timmy.forward(25)
# for i in range (10):
#     color = random.choice(list_colors)
#     steps = int(random.randint(25, 100))
#     angle = int(random.randint(0,360))
#     timmy.color(color)
#     timmy.forward(steps)
#     timmy.right(angle)
# my_screen = Screen()
# print(my_screen.canvheight)
# my_screen.exitonclick()



# pypi.org
# terminal : python -m pip install "prettytable"
# pip table

#                       pascal case
from prettytable import PrettyTable

table = PrettyTable()
table.add_column("Pokemon Name", ["Pikachu", "Squirtle", "Charmander"])
table.add_column("Type", ["Electric", "Water", "Fire"])
table.align = "c"
print(table)