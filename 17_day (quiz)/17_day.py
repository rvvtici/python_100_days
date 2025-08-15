    # creates blueprint (planta)
class User:  # constructer 

    def __init__(self, user_id, username): # toda vez que um novo objeto é criado nessa classe, precisa dar o id e username.
        self.id = user_id
        self.username = username 
        self.followers = 0 # valor default
        self.following = 0
        # print("new user being created...") # toda vez que um novo user (new object) é criado, printa isso

    # funcao associada a um objeto = metodo
    def follow(self, user):
        user.followers += 1
        self.following += 1

               # atributos
user_1 = User("001", "ravi")
user_2 = User("002", "jonas")

user_1.follow(user_2)
print(user_1.followers)
print(user_1.following)
print(user_2.followers)
print(user_2.following)