print(''' ,adPPYba, ,adPPYYba,  ,adPPYba, ,adPPYba, ,adPPYYba, 8b,dPPYba,  
a8"     "" ""     'Y8 a8P_____88 I8[    "" ""     'Y8 88P'   "Y8  
8b         ,adPPPPP88 8PP"""""""  '"Y8ba,  ,adPPPPP88 88          
"8a,   ,aa 88,    ,88 "8b,   ,aa aa    ]8I 88,    ,88 88          
 '"Ybbd8"' '"8bbdP"Y8  '"Ybbd8"' '"YbbdP"' '"8bbdP"Y8 88   
            88             88                                 
           ""             88                                 
                          88                                 
 ,adPPYba, 88 8b,dPPYba,  88,dPPYba,   ,adPPYba, 8b,dPPYba,  
a8"     "" 88 88P'    "8a 88P'    "8a a8P_____88 88P'   "Y8  
8b         88 88       d8 88       88 8PP""""""" 88          
"8a,   ,aa 88 88b,   ,a8" 88       88 "8b,   ,aa 88          
 '"Ybbd8"' 88 88'YbbdP"'  88       88  '"Ybbd8"' 88          
              88                                             
              88  ''')
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

again = ""
while again != "no":
    option = input('''Type "encode" to encrypt, type "decode" to decrypt:\n''')

    message = input("Type your message:\n")
    shift = int(input("Type the shift number:\n"))

    def encrypt(message, shift):
        modified_message = ""

        for letter in message:
            shifted_position = alphabet.index(letter) + shift
            if shifted_position > 25:
                shifted_position -= 26
            modified_message += alphabet[shifted_position]
        print('''Here's the "{}" result: {}'''.format(message, modified_message))

    def decrypt(message, shift):
        modified_message = ""
        
        for letter in message:
            shifted_position = alphabet.index(letter) - shift
            if shifted_position <= 0:
                shifted_position += 26
            modified_message += alphabet[shifted_position]
        print('''Here's the "{}" result: {}'''.format(message, modified_message))

    if option == "encode":
        encrypt(message, shift)
    else:
        decrypt(message, shift)

    again = input('''Type "yes" if you want ot go again. Otherwise type "no"\n''')
print("Goodbye")






# def calculate_love_score(name1, name2):
#     name1 = name1.lower()
#     name2 = name2.lower()
#     list1 = list(name1)
#     list2 = list(name2)
#     score1 = 0
#     score2 = 0

#     for num in range(0,len(list1)):
#         if list1[num] == "t" or list1[num] == "r" or list1[num] == "e" or list1[num] == "u":
#             score1 += 1 
#     for num in range(0,len(list2)):
#         if list2[num] == "t" or list2[num] == "r" or list2[num] == "e" or list2[num] == "u":
#             score1 += 1 


#     for num in range(0,len(list1)):
#         if list1[num] == "l" or list1[num] == "o" or list1[num] == "v" or list1[num] == "e":
#             score2 += 1 
#     for num in range(0,len(list2)):
#         if list2[num] == "l" or list2[num] == "o" or list2[num] == "v" or list2[num] == "e":
#             score2 += 1 

#     score3 = str(score1) + str(score2)
#     print(score3)
    
    
# calculate_love_score("Kanye West", "Kim Kardashian")