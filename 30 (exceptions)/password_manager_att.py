import tkinter
from tkinter import *
from tkinter import messagebox
from random import choice, randint, shuffle
import pyperclip
import json

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '@', '#', '$', '%', '&', '*', '(', ')'] 

    password_letters = [choice(letters) for _ in range(randint(8,10))]
    password_symbols = [choice(symbols) for _ in range(randint(2,4))]
    password_numbers = [choice(numbers) for _ in range(randint(2,4))]

    password_list = password_letters + password_symbols + password_numbers
    shuffle(password_list)

    password = "".join(password_list)

    password_input.insert(0, password)
    pyperclip.copy(password)

# ---------------------------- SAVE PASSWORD ------------------------------- #

def save_password():
    website = website_input.get()
    email = email_input.get()
    password = password_input.get()
    new_data = {
        website : {
            "email": email,
            "password": password
        }
    }

    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title="Oops", message="Please make sure you haven't left any fields empty.")
    else:
        try:
            with open("30 (exceptions)/data.json", "r") as file:
                #read json file, turns the json format into dictionary
                data = json.load(file) 
                # updating old data with new data
                data.update(new_data)
        except FileNotFoundError:
            with open("30 (exceptions)/data.json", "w") as file:
                # saving the new data (write into json file)
                json.dump(new_data, file, indent=4)
        else:
            with open("30 (exceptions)/data.json", "w") as file:
                # saving the new data (write into json file)
                json.dump(data, file, indent=4)
        finally:
                website_input.delete(0, END)
                password_input.delete(0, END)
        
def find_password():
    try:     
        website = website_input.get()
        with open("30 (exceptions)/data.json", "r") as file:
            data = json.load(file)
            # messagebox.showinfo(message=website[email])
            messagebox.showinfo(title="info", message="email: {}\npassword: {}".format(data[website]["email"], data[website]["password"]))
    except FileNotFoundError:
        messagebox.showinfo(title="Oops", message="No Data File Found.")
    except KeyError:
        messagebox.showinfo(title="Oops", message="No details for the website exists.")
        


# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("password manager")
window.config(padx=50, pady=50)

#img
canvas = Canvas(width=200, height=200)
img = PhotoImage(file="30 (exceptions)/logo.png")
canvas.create_image(100,100,image=img)
canvas.grid(column=1, row=0)

#website
website_label = Label(text="Website:")
website_label.grid(column=0, row=1)
website_input = Entry(width=35)
website_input.focus()
website_input.grid(column=1, row=1)

#search
search_button = Button(text="Search", command=find_password)
search_button.grid(row=1, column=2, sticky="EW")

#email/username
email_label = Label(text="Email/Username:")
email_label.grid(column=0, row=2)
email_input = Entry(width=35)
email_input.grid(column=1, row=2,  sticky="EW", columnspan=2)
email_input.insert(0, "rvvtici@gmail.com") #0 ou END

#password
password_label = Label(text="Password:")
password_label.grid(column=0, row=3)
password_input = Entry(width=21)
password_input.grid(column=1, row=3, sticky="EW")
password_button = Button(text="Generate Password", command=generate_password)
password_button.grid(column=2, row=3)

#addbutton
add_button = Button(text="Add", width=36, command=save_password)
add_button.grid(row=4, column=1, columnspan=2, sticky="EW")




window.mainloop()