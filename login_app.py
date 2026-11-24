from tkinter import *

root = Tk()
root.title("Login App")
root.geometry("400x400")

frame = Frame(master=root, height=200, width=360, bg="#d0efff")

#add widgets
#addlabels

lbl1 = Label(frame, text = "Full name", bg = "#3895D3", fg = "white", width = 12)
lbl2 = Label(frame, text = "Email ID", bg = "#3895D3", fg = "white", width = 12)
lbl3 = Label(frame, text = "Password", bg = "#3895D3", fg = "white", width = 12)

name_entry = Entry(frame)
email_entry = Entry(frame)
password_entry = Entry(frame, show="*")

def display():
    name = name_entry.get()
    greet = "Hey " + name
    message = "\nCongratulations for your new account!"
    textbox.insert(END, greet)
    textbox.insert(END, message)

