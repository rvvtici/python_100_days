import tkinter
from tkinter import *
import math


# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Palatino Linotype"
WORK_MIN = 3
SHORT_BREAK_MIN = 1
LONG_BREAK_MIN = 2
reps = 0
timer = None

# ---------------------------- TIMER RESET ------------------------------- # 

def reset_timer():
    window.after_cancel(timer)
    canvas.itemconfig(timer_text, text="00:00")
    title_label.config(text="timer")
    checkmarks.config(text="")
    global reps
    reps = 0

# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global reps
    reps += 1

    work_sec = WORK_MIN * 3
    short_break_sec = SHORT_BREAK_MIN *3
    long_breack_sec = LONG_BREAK_MIN * 3

    print(reps)
    if reps % 2 == 1:
        countdown(work_sec)
        title_label.config(text="work", fg=PINK)
    elif reps % 2 == 0:
        title_label.config(text="break", fg=RED)
        if reps <= 6:
            countdown(short_break_sec)
        else:
            countdown(long_breack_sec)
    
    #countdown(10) #5min

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
# ja que o gui demanda uma ação do usuário para realizar uma consequência, 
# precisamos do after para que essa consequência ocorra independente da ação do user
def countdown(count):
    count_min = math.floor(count / 60)
    count_sec = (count % 60)
    if count_sec < 10:
        count_sec = "0" + str(count_sec) #https://stackoverflow.com/questions/11328920/is-python-strongly-typed
    if count_min < 10:
        count_min = "0" + str(count_min)


    
    canvas.itemconfig(timer_text, text=F"{count_min}:{count_sec}")
    #print(count)
    global timer
    if count > 0:
        timer = window.after(1000, countdown, count-1)
    else:
        start_timer()
        marks = ""
        work_sessions = math.floor(reps/2)
        for _ in range(work_sessions):
            marks += "X"
        checkmarks.config(text=marks)
        

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Pomodoro")
window.config(padx=50, pady=50, bg=YELLOW, highlightthickness=0)


title_label = Label(text="Timer ^-^", fg=GREEN, bg=YELLOW, font=(FONT_NAME,50))
title_label.grid(column=1, row=0)

canvas = Canvas(width=200, height=224)
tomato_img = PhotoImage(file="28 (pomodoro)/tomato.png")
canvas.create_image(100, 112, image=tomato_img)
timer_text = canvas.create_text(100, 130, text="00:00", fill=PINK, font=(FONT_NAME,35,"bold"))
canvas.grid(column=1, row=1)

start_button = Button(text="Start", highlightthickness=0, command=start_timer)
start_button.grid(column=0, row=2)

reset_button = Button(text="Reset", highlightthickness=0, command=reset_timer)
reset_button.grid(column=2, row=2)

checkmarks = Label(text="", fg=PINK, font=(FONT_NAME, 30))
checkmarks.grid(column=1, row=2)





window.mainloop()