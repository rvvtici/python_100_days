import turtle
import pandas

screen = turtle.Screen()
screen.title("BRASIL")
screen.setup(480, 480)
image = "25/mapa_brasil.gif"
screen.addshape(image)
turtle.shape(image)

# def get_mouse_click_coor(x, y):
#     print(x,y)

# turtle.onscreenclick(get_mouse_click_coor)

data = pandas.read_csv("25/estados.csv")
all_states = data.state.to_list()
guessed_states = []

while len(guessed_states) < 27: 
    if len(guessed_states) == 0:
        answer_state = screen.textinput(title="Adivinhe o estado", prompt="Qual o nome do estado?")
    else:
        answer_state = screen.textinput(title="{}/27 estados".format(len(guessed_states)), prompt="Qual o nome do estado?")
    if answer_state in all_states:
        guessed_states.append(answer_state)
        state = data[data.state == answer_state]
        x = state.x.values[0]
        y = state.y.values[0]
        # print (state.x,state.y)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        t.goto(x,y)
        t.write(answer_state)
    if answer_state == "Exit":
        # missing_states = []
        # for state in all_states:
        #     if state not in guessed_states:
        #         missing_states.append(state)
        missing_states = [state for state in all_states if state not in guessed_states]
        new_data = pandas.DataFrame(missing_states)
        new_data.to_csv("states_to_learn.csv")
        break



# correct_answers = 0
# while(correct_answers < 27):
#     if correct_answers < 1:
#         answer_state = screen.textinput(title="Adivinhe o estado", prompt="Qual o nome do estado?")
#     else:
#         answer_state = screen.textinput(title="{}/27 acertos".format(correct_answers), prompt="Qual o nome do estado?")
    
#     linha = data[data.state == answer_state]
#     print(answer_state)
#     print(linha.x.values[0])
#     # linha_estado = linha.state[0]
#     # print(linha_estado)
#     # x = (linha.x) 
#     # y = (linha.y)



turtle.mainloop()
