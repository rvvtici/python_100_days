# numero com resto? 10 % 2 == 0; 10 % 3 == 1
# ver se é par : num % 2 se == 0, par. se == 1, impar
# and, or, not


# height = int(input("what is your height in cm?"))
# bill = 0

# if height >= 120:
#     print("you can ride the rollercoaster")
#     age = int(input("what is your age?"))
#     if age <= 12:
#         bill = 5
#     elif age <= 18:
#         bill = 7
#     else:
#         bill = 10
#     wants_photo = input("photo?")
#     if wants_photo == "y":
#         bill += 3
#     print("final bill: {}".format(bill))
# else:
#     print("cant")



# print("Welcome to Python Pizza Deliveries!")
# size = input("What size pizza do you want? S, M or L: ")
# pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
# extra_cheese = input("Do you want extra cheese? Y or N: ")

# bill = 0
# if size == "S":
#     bill += 15
# elif size == "M":
#     bill += 20
# else:
#     bill += 25
# if pepperoni == "Y":
#     if size == "S":
#         bill += 2
#     else:
#         bill += 3
# if extra_cheese == "Y":
#     bill += 1

# print("Your final bill is: ${}".format(bill))



print('''*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     '"=.|                  |
|___________________|__"=._o'"-._        '"=.______________|___________________
          |                '"=._o'"=._      _'"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; '"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .' ' '' ,  '"-._"-._   ". '__|___________________
          |           |o'"=._' , "' '; .". ,  "-._"-._; ;              |
 _________|___________| ;'-.o'"=._; ." ' ''."' . "-._ /_______________|_______
|                   | |o;    '"-.o'"=._''  '' " ,__.--o;   |
|___________________|_| ;     (#) '-.o '"=.'_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      '".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************''')

print("Welcome to Treasure Island.\n Your mission is to find the treasure.")
road = input('''You're at a cross road. Where do your want to go?\nType "left" or "right"\n''')
if road == "left":
    lake = input('''You've come to a lkae. There is an island in the middle of the lake.\nType "wait" to wait for a  boat. Type "swim" to swim across.\n''')
    if lake == "wait":
        door = input('''You arrive at the isalnd uharmed. There is a house with 3 doors.\nOne red, one yellow and one blue. Which colour do you choose?\n''')
        if door == "red":
            print("Burned by fire. Game over")
        elif door == "yellow":
            print("You win!")
        elif door == "blue":
            print("Eaten by beasts. Game over")
        else:
            print("Game over.")
    else:
        print("Attacked by trout. Game over")
else:
    print("Fall into a hole. Game over")