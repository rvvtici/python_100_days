# tamanho = int(input("tamanho da matriz quadrada: "))
# matrix = []
# for i in range(tamanho):    
#     a = []
#     for j in range(tamanho): 
#         num = 1  
#         a.append(num+i*j)
#     matrix.append(a)
# for row in range(tamanho):
#     for column in range(tamanho):
#         print(matrix[row][column], end=" ")
#     print()

##sum() → soma uma lista
##max() → pega o maior de uma lista
# lista = [20, 30, 40, 21, 53, 90, 80]
# fixo = 0
# for num in lista:
#     if num > fixo:
#         fixo = num
# print("Maior numero: {}".format(fixo))

# for num in range(0, 5): #nao inclue o 5
#     print(num)

import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters= int(input("How many letters would you like in your password?\n")) 
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

senha = []
for num in range(0, nr_letters):
    aleatorio = random.randint(0, len(letters))
    senha.append(letters[aleatorio])
for num in range(0, nr_symbols):
    aleatorio = random.randint(0, len(symbols))
    senha.append(symbols[aleatorio])
for num in range(0, nr_numbers):
    aleatorio = random.randint(0, len(numbers))
    senha.append(numbers[aleatorio])

print(senha)
random.shuffle(senha)
print(senha)

password = ""
for char in senha:
    password += char
print(password)