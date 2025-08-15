# csv + pandas library

#exemplo de comma separeted values (csv): 
# day,temp,condition
# Monday,12,Sunny
# Tuesday,14,Rain
# Wednesday,15,Rain
# Thursday,14,Cloudy
# Friday,21,Sunny
# Saturday,22,Sunny
# Sunday,24,Sunny


# weather_file = (open("25/weather_data.csv", "r"))
# weather_data = weather_file.readlines()
# print(weather_data)


# import csv
# weather_file = open("25/weather_data.csv", "r")
# data = csv.reader(weather_file)
# temperatures = []
# for row in data:
#     if row[1] != "temp":
#         temperatures.append(int(row[1]))
#     print(row)
# print(temperatures)

    
# #easier than csv.
# import pandas
# data = pandas.read_csv("25/weather_data.csv")
# # print(data["temp"])
# # print(data)
# # series : coluna
# # dataframe : tabela inteira
# data_dict = data.to_dict()
# print(data_dict)
# temp_list = data["temp"].to_list()
# print(temp_list)

# tamanho = len(temp_list)
# soma = 0
# for temp in temp_list:
#     soma += temp
# resultado = soma/tamanho
# print(resultado)

# print(data["temp"].max())
# data.temp

# # get data in columns
# print(data["condition"])
# print(data.condition)

import pandas
data = pandas.read_csv("25/weather_data.csv")

# # get data in row
# print(data[data.day == "Monday"])
# print(data[data.temp == data.temp.max()])

monday = data[data.day == "Monday"]
monday_temp = monday.temp[0]
print(monday_temp * 2)

# # create a dataframe from scratch
# data_dict = {
#     "nomes": ["jonas", "brothers"],
#     "ano": ["1231", "1244"]
# }
# data = pandas.DataFrame(data_dict)
# # print(data)
# data.to_csv("25/oii.csv")

# #quantos esquilos tem e suas respectivas cores
# squirrel_data = pandas.read_csv("25/2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
# gray = squirrel_data[squirrel_data["Primary Fur Color"] == "Gray"]
# cinnamon = squirrel_data[squirrel_data["Primary Fur Color"] == "Cinnamon"]
# black = squirrel_data[squirrel_data["Primary Fur Color"] == "Black"]
# print(len(gray))
# print(len(cinnamon))
# print(len(black))
# #criar tabela com os numeros e cores
# squirrel_dict = {
#     "colors": ["gray", "cinnamon", "black"],
#     "quantity": [len(gray), len(cinnamon), len(black)]
# }
# data = pandas.DataFrame(squirrel_dict)
# print(data)
# data.to_csv("25/colors_and_quantity_squirrels.csv")





