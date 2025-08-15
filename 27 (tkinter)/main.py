import tkinter
from tkinter import *

window = tkinter.Tk()
window.title("Milhas para quilômetros")
window.config(padx=20, pady=20)
#window.minsize(width=100,height=30)

def convert():
    input_convert = float(input.get())
    input_convert *= 1.609
    converted_label.config(text=f"{input_convert}")


#entry
input = Entry(width=7)
input.grid(row=0, column=1)

#miles
miles_label = tkinter.Label(text="Miles")
miles_label.grid(row=0, column=2)

#equal label
equal_label = tkinter.Label(text="is equal to")
equal_label.grid(row=1, column=0)

#converted_label
converted_label = tkinter.Label(text="0")
converted_label.grid(row=1, column=1)

#km_label
km_label = tkinter.Label(text="Km")
km_label.grid(row=1, column=2)

#bt_calculate
bt_calculate = Button(text="Calculate", command=convert)
bt_calculate.grid(column=1, row=3)









window.mainloop()