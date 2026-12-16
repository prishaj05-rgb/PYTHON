from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("200x200")

#function for displaying warning message
#this will be called once the button is clicked

def msg():
    messagebox.showwarning("Alert", "Stop! Virus found!")
    messagebox.showinfo("Alert", "Stop! Virus found!")
    messagebox.askretrycancel("Alert", "Stop! Virus found!")
    messagebox.askokcancel("Alert", "Stop! Virus found!")
    messagebox.askquestion("Alert", "Stop! Virus found!")
    messagebox.askyesno("Alert", "Stop! Virus found!")
    messagebox.askyesnocancel("Alert", "Stop! Virus found!")
    

button = Button(root, text="scan for virus", command=msg)
button.place (x=40, y=80)

root.mainloop()
