from game_data import data
from art import higher_lower, vs
import random
import os

def who_has_more_followers(compare_a, compare_b):
    if data[compare_a]["follower_count"] > data[compare_b]["follower_count"]:
        right_answer = "A"
        return right_answer, compare_a
    else:
        right_answer = "B"
        return right_answer, compare_b
    
def higher_lower_game():
    score = 0
    first_person = random.randint(0, 49)
    while True:
        os.system("cls")
        print(higher_lower)
        if score > 0:
            print("You're right! Current score: {}".format(score))

        while True: # jogadores nao serem iguais.
            second_person = random.randint(0, 49)
            if second_person == first_person:
                second_person = random.randint(0, 49)
            else:
                break
        print("Compare A: {}, a {}, from {}".format(data[first_person]["name"], data[first_person]["description"], data[first_person]["country"]))
        print(vs)
        print("Against B: {}, a {}, from {}".format(data[second_person]["name"], data[second_person]["description"], data[second_person]["country"]))
        
        answer = input("Who has more followers? Type 'A' or 'B': " )
        if answer == who_has_more_followers(first_person, second_person)[0]:
            first_person = who_has_more_followers(first_person, second_person)[1]
            first_person = who_has_more_followers(first_person, second_person)[1]
            score += 1  
        else:
            os.system("cls")
            print("Sorry, that's wrong. Final score: {}".format(score))
            again = input("Do you want to play again? Type 'Y' or 'N': " )
            if again == "Y" or again == "y":
                higher_lower_game()
            else:
                print("Goodbye.")
                return

higher_lower_game()
