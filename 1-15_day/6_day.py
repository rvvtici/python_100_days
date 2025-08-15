def funcao():
    print("oi")
    print("tchau")

funcao()
something_is_true = 0
while something_is_true < 4:
    print("oi")
    something_is_true += 1

def turn_right():
    turn_left()
    turn_left()
    turn_left()
    
while not at_goal():
    if front_is_clear() and right_is_clear():
        move()
    elif right_is_clear():
        turn_right()
        move()
    elif front_is_clear():
        move()
    else:
        turn_left()    