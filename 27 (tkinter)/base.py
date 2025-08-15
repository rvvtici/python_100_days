import tkinter# se for usar so um, melhor evitar *
from tkinter import *

def button_clicked():
    #my_label.config(text="I got clicked")
    my_label.config(text=input.get())


window = tkinter.Tk()
window.title("TKINTER")
window.minsize(width=500, height=300)
window.config(padx=100, pady=200)

#Label
my_label = tkinter.Label(text="I Am a Label", font=("Arial", 24, "italic"))
my_label["text"] = "New text"
my_label.config(text="Novo texto")
#my_label.pack(expand="true") #label no centro
#my_label.place(x=0, y=0)
my_label.grid(column=0, row=0)
my_label.config(padx=50, pady=50)

#Button
button = Button(text="Click Me", command=button_clicked) #>nao< é command=button_clicked()
button.grid(column=1, row=1)

#New Button
new_button = Button(text="oii")
new_button.grid(row=0,column=2)

#Entry
input = Entry(width=10)
input.grid(column=3, row=2)




window.mainloop()