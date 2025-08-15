print(''' _                                             
| |                                            
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __  
| '_ \ / _' | '_ \ / _' | '_ ' _ \ / _' | '_ \ 
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |                      
                   |___/''')

def cinco():
    print('''  +---+
  |   |
  O   |
      |
      |
      |
=========''')
def quatro():
    print('''  +---+
  |   |
  O   |
  |   |
      |
      |
=========''')
def tres():
    print('''  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''')
def dois():
    print('''  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''')
def um():
    print('''  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''')

palavra = "abacaxi"
lista_palavra = list(palavra)
traco = ""
for _ in range(0, len(palavra)):
    traco += "_"
print("Word to guess: {}".format(traco))
lista_traco = list(traco)

word_size = len(palavra)
lifes = 6

while (traco != palavra) and (lifes >= 0):
    print("***************{}/6 lives left***************".format(lifes))
    if lifes == 5:
        cinco()
    elif lifes == 4:
        quatro()
    elif lifes == 3:
        tres()
    elif lifes == 2:
        dois() 
    elif lifes == 1:
        um()
        
    letter = input("\nGuess a letter: ").lower()
    if letter not in lista_palavra:
        lifes -= 1
        print("You guessed {}, that's not in the word. You lose a life.".format)
    #substituir caso a letra esteja correta]
    for num in range(0, word_size):
        if letter == lista_palavra[num]:
            lista_traco[num] = letter
    traco = ""
    for letter in lista_traco:
        traco += letter
    print("lifes remaining: {}".format(lifes))
    print("Word to guess: {}".format(traco))

if lifes < 0:
    print("IT WAS {}! YOU LOSE".format(palavra))
else:
    print("ganhou legal")