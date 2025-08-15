import random
rock = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""
paper = """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""
scissors = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""
game_images = [rock, paper, scissors]

person = int(input("What do you choose?\n0. Rock\n1. Paper\n2. Scissors\n"))
print(game_images[person])
    
computer = random.randint(0,2)
print("Computer chose: {}".format(game_images[computer]))

if (computer == 0 and person == 0) or (computer == 1 and person == 1) or (computer == 2 and person == 2):
    print("Draw")
elif (computer == 1 and person == 0) or (computer == 2 and person == 1) or (computer == 0 and person == 2):
    print("You lose")
else:
    print("You win")

# import random
# friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]
# num = random.randint(0, len(friends)-1)
# print("{}".format(friends[num]))