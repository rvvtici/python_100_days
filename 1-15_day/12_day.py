#                             # local scope: dentro de funções
# enemies = 1                 # global scope → evitar usar.
# def increase_enemies():
#     enemies = 2             # local scope
#     print("enemies: {}".format(enemies))
# increase_enemies()
# print("enemies: {}".format(enemies))

# player_health = 10
# def drink_potion():         # variaveis definidas dentro de funções só funcionam dentro delas
#     potion_strength = 2
#     print(player_health)
# drink_potion()
# print(potion_strength)      # não funciona: variável declarada dentro de uma função. só funciona dentro da função.
#                             # se for declarada em um if, for, funciona.

    
# def is_prime(num):
#     for div in range (1, num+1):
#         if num % div == 0:
#             if div == num or div == 1:
#                 continue
#             else:
#                 return False
#     else:
#         return True
# print(is_prime(7))
# print(is_prime(14))

# enemies = 1
# def increase_enemies(enemies):
#     enemies += 1
#     return enemies
# print (increase_enemies(enemies))
# print(enemies)

import random

art = """                                                          
                        _   _                        _           
 ___ _ _ ___ ___ ___   | |_| |_ ___    ___ _ _ _____| |_ ___ ___ 
| . | | | -_|_ -|_ -|  |  _|   | -_|  |   | | |     | . | -_|  _|
|_  |___|___|___|___|  |_| |_|_|___|  |_|_|___|_|_|_|___|___|_|  
|___|                                                            """


def random_number():
    return random.randint(1, 100) # 1 - 100. 

def choose_difficulty():
    while True: # choose difficulty
        difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ")
        if difficulty == "easy":
            lives = 10
            return lives
        elif difficulty == "hard":
            lives = 5
            return lives
        else:
            print("Invalid difficulty. Type again.")
            continue

def compare(lives, number, guess):
    if guess < number:
        print("Too low.")
    elif guess > number:
        print("Too high.")

    return lives

def number_guessing_game():
    print(art)
    print("Welcome to the Number Guessing Game!\nI'm thinking of a number between 1 and 100.")

    number = random_number()
    lives = choose_difficulty()

    guess = 0
    while guess != number:
        print("You have {} attempts remaining to guess the number.".format(lives))
        guess = int(input("Make a guess: "))
        if guess == number:
            print("You got it! The answer was {}.". format(number))
            break
        elif lives == 0 and guess != number:
            print("You've run out of guesses. The number was {}.".format(number))
            break
        else:
            lives = compare(lives, number, guess)
            lives -= 1
number_guessing_game()