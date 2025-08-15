import tkinter
from tkinter import *
from tkinter import messagebox
import pyperclip

def save_link():
    website = website_input.get()
    if len(website) == 0:
        pass
    else:
        file = open("29 (password manager)/sites.txt", "a")
        file.write(f"{website}\n")
        file.close()
        website_input.delete(0, END)

def excluir_tudo():
    is_ok = messagebox.askokcancel(title="links", message=f"excluir td?")

    if is_ok:
        file = open("29 (password manager)/sites.txt", "w")
        file.write("")
        file.close()


window = Tk()

window.title("estagio")
window.config (padx=30, pady=30)

website_label = Label(text="site:")
website_label.grid(column=0, row=0)
website_input = Entry(width=50)
website_input.focus()
website_input.grid(column=0, row=1)
# website_button = Button(text="add", width=36, command=save_link)
# website_button.pack()

window.bind('<Return>', lambda event: save_link()) #padrao do tkinter: event = savelink(key). lambda cria funcao anonima

def listbox_used(event):
    password = listbox.get(listbox.curselection()) 
    print(password)
    pyperclip.copy(password)

listbox = Listbox()
fruits = ["apple", "pear"]
file = open("29 (password manager)/sites.txt", "r")
lines = file.readlines()
for line in lines:
    listbox.insert(lines.index(line), line)
file.close()
listbox.bind("<<ListboxSelect>>", listbox_used)
listbox.grid(column=0, row=2, padx=20, pady=20)

excluir_itens = Button(text="excluir tudo", command=excluir_tudo)
excluir_itens.grid(column=0, row=3)

window.mainloop()