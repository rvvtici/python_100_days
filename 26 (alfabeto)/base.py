# list comprehension
numbers = [1, 2, 3]
new_numbers = [n+1 for n in numbers]
print(numbers)
print(new_numbers)

name = "Ravi"
new_list = [letter for letter in name]
print(new_list)

range_list = [n * 2 for n in range (1,5)]
print(range_list)

names = ["Jonas", "Alex", "Beth", "Caroline", "Dave", "Eleanor", "Freddie"]
short_list = [name for name in names if len(name) < 5]
long_list = [name.upper() for name in names if len(name) > 5]
print(short_list)
print(long_list)

# with open("file1.txt") as f1:
#     list1 = [int(number.strip()) for number in f1] # 1 2 3 4 5 6 7 8
# with open("file2.txt") as f2:
#     list2 = [int(number.strip()) for number in f2] # 2 5 6 7
# print(list1)
# print(list2)
# result = [number for number in list1 if number in list2]
# print(result)

import random
# new_dict = {new_key:new_value for (key, value) in dict.items() if test}
students_scores = {student:random.randint(1,100) for student in names}
passed_students = {student:score for (student, score) in students_scores.items() if score >= 60}
print(students_scores)
print(passed_students)

sentence = "What is the Airspeed Velocity of an Unladen Swallow?"
result = {word:len(word) for word in sentence.split()}
print(result)

weather_c = {"Monday": 12, "Tuesday": 14, "Wednesday": 15, "Thursday": 14, "Friday": 21, "Saturday": 22, "Sunday": 24}
weather_f = {day:((temp * 9/5) + 32) for (day,temp) in weather_c.items()}
print(weather_f)

student_dict = {
    "student": ["a", "b", "c"],
    "score": [24, 64, 76]
}
#Looping thorugh dictionaries:
for (key, value) in student_dict.items():
    print(value)
    print(key)

import pandas
student_data_frame = pandas.DataFrame(student_dict)
print(student_data_frame)
#Loop through a data frame
for (key,value) in student_data_frame.items():
    print(value)
    print(key)

#Loop through rows of a data frame
for (index, row) in student_data_frame.iterrows():
    if row.student == "a": #print(row), print(row.student), print(row.score)
        print(row.score)