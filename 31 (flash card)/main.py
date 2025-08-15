import tkinter
from tkinter import *

BACKGROUND_COLOR = "#B1DDC6"

window = Tk()
window.title("Flash")
window.config(padx=50, pady=50, background=BACKGROUND_COLOR)

canvas = Canvas(width=800, height=526)
card_front_img = PhotoImage(file="31 (flash card)/card_front.png")
canvas.create_image(800/2, 526/2, image=card_front_img)
canvas.grid(column=0, row=0, columnspan=2, sticky="EW")

right_img = PhotoImage(file="31 (flash card)/right.png")
canvas.create_image(200/2, 200/2, image=right_img )
canvas.grid(column=0, row=2)




window.mainloop()
