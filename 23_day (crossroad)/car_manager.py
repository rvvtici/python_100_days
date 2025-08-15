from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10
LEFT = 180

class CarManager(Turtle):
    def __init__(self):
        self.all_cars = []
        
    def create_cars(self):
        random_chance = random.randint(1,7)
        if random_chance == 1:
            new_car = Turtle("square")
            new_car.penup()
            new_car.shapesize(1, 2)
            new_car.color(random.choice(COLORS))
            new_car.setheading(LEFT)
            new_car.goto((300, random.randint(-250, 250)))
            self.all_cars.append(new_car)
            self.car_speed = STARTING_MOVE_DISTANCE

    def move_cars(self):
        for car in self.all_cars:
            car.forward(self.car_speed)
            if car.xcor() <= -300:
                car.goto((280, random.randint(-280, 280)))

    def level_up(self):
        self.car_speed += MOVE_INCREMENT