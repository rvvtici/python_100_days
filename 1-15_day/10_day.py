# ## 01
# def format_name (f_name, l_name):
#     """Take a first name and last name"""
#     if f_name == "" or l_name == "":
#         return "You did not provide valid inputs"
#     formated_f_name = f_name.title()
#     formated_l_name = l_name.title()
#     return "Result: {} {}".format(formated_f_name, formated_l_name)
# formated_string = format_name(input("What is your first name?: "), input("What is your last name?: "))
# print(formated_string)
# ## 02
# def is_leap_year(year):
#     return (year % 4 == 0) and (year % 100 != 0) or (year % 400 == 0)
# output = is_leap_year(2024)
# print(output)
# ## 03
# def outer_function(a, b):
#     def inner_function(c, d):
#         return c + d
#     return inner_function(a, b)
# result = outer_function(5, 10)
# print(result)

import os

def add(a,b):
    return a + b
def sub(a,b):
    return a - b
def multi(a,b):
    return a * b
def div(a,b):
    return a / b

operations = {
    "+" : add,
    "-" : sub,
    "*" : multi,
    "/" : div
}

def calculator():
    should_accumulate = True
    first_number = float(input("What's the first number?: "))
    while should_accumulate:
        for symbol in operations:
            print("[{}]".format(symbol))
        operation = input("Pick an operation: ")
        second_number = float(input("What's the next number?: "))
        answer = operations[operation](first_number, second_number)
        print("{} {} {} = {}".format(first_number, operation, second_number, answer))
        again = input('Type "y" to continue calculating with {}, or type "n" to start a new calculation: '.format(answer))
        if again == "y":
            first_number = answer
        else:
            should_accumulate = False
            os.system("cls")
            calculator()
calculator()