# def foo(a, b=4, c=6):
#    print(a,b,c)
# foo(1, c=7)
#output: 1, 4, 7


# *args = argumentos. aceita qualquer quantidade de argumentos/variáveis.
# no print(add(variaveis)), infinitos números de variáveis podem ser adicionados à função. é isso oq devs usam normalmente.
# def add(*args):
#     # print(args[0])    # output = 2
#     sum = 0
#     for n in args:
#         sum += n
#     return(sum)
# print(add(2,3,5))


# def all_aboard(a, *args, **kw): 
#     print(a, args, kw)
# all_aboard(4, 7, 3, 0, x=10, y=64)
#output: 4 (7, 3, 0) {'x': 10, 'y': 64}

# para se referir à uma variável específica, sem utilizar o idx:
# # ** = unlimitated keyargument
# vira um dicionário, sendo assim da pra usar tudo de key, value
# def calculate(n, **kwargs): 
#     #print(kwargs) → printa dicionário
#     n += kwargs["add"]
#     n *= kwargs["mult"]
#     print(n)
# calculate (2, add=3, mult=4)


# é assim que o tkinter usa para colocar infinitas variáveis e as nao utilizadas nao interferirem no uso das outras
class Car:
    def __init__(self, **kw):
        self.make = kw.get("make") # se fosse kw["make"], caso o make não fosse preenchido, dava erro
        self.model = kw.get("model")
my_car = Car(make="Nissan", model="GT-R") 
print(my_car.model)       