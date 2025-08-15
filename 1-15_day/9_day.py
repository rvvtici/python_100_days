# dictionary = { 
#     "a" : "oi",
#     "b" : "tchau"
# }

# print(dictionary["a"])
# dictionary["a"] = "ola"
# print(dictionary["a"])

# for key in dictionary:
#     print(key)              #key
#     print(dictionary[key])  #value

# # items = dictionary.items()
# # keys = dictionary.keys()
# # values = dictionary.values()

# student_scores = {
#     'Harry': 88,
#     'Ron': 78,
#     'Hermione': 95,
#     'Draco': 75,
#     'Neville': 60
# }
# student_grades = {}
# for key in student_scores:
#     if student_scores[key] >= 91 and student_scores[key] <= 100:
#         student_grades[key] = "Outstanding"
#     elif student_scores[key] >= 81 and student_scores[key] <= 90:
#         student_grades[key] = "Exceeds Expectations"
#     elif student_scores[key] >= 71 and student_scores[key] <= 80:
#         student_grades[key] = "Acceptable"
#     else:
#         student_grades[key] = "Fail"
# for key in student_grades:
#     print("'{}': {}".format(key, student_grades[key]))

# capitals = {
#     "France" : "Paris",
#     "Germany" : "Berlin"
# }
# travel_log = {
#     "France" : ["Paris", "Lille", "Dijon"],
#     "Germany" : ["Stuttgart", "Berlin"]
# }
# nested_list = ["A", "B", ["C", "D"]]
# print(travel_log["France"][1])
# print(nested_list[2][1])
# travel_log_dic = {
#     "France" : {
#         "cities_visited" : ["Paris", "Lille", "Dijon"],
#         "total_visits" : 8
#     },
#     "Germany" : {
#         "cities_visited" : ["Berlin", "Hamburg", "Stuttgart"],
#         "total_visits" : 5
#     }
# }
# print(travel_log_dic["Germany"]["cities_visited"][2])

from art import bid_art
import os
print(bid_art)

def find_highest_bidder(bidding_record):
    highest_bid = 0
    winner = ""
    for bidder in bidding_record:
        bid_amount = int(bidding_record[bidder])
        if int(bid_amount) > int(highest_bid):
            highest_bid = bids[bidder]
            winner = bidder
    print("The winner is {} with a bid of ${}".format(winner, highest_bid))

bidding_finished = False
bids = {}
while not bidding_finished:
    name = input("What is your name?: ")
    bid = (input("What is your bid?: $"))
    bids[name] = bid
    should_continue = input('''Are there any other bidders? Type "yes" or "no": ''')
    if should_continue == "yes":
        os.system("cls")
    elif should_continue == "no":
        bidding_finished = True
        find_highest_bidder(bids)

