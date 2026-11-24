#import necessary libraries
from tkinter import *

#create window
p = Tk()
p.title("NumberPad")
p.geometry("250x230")

#create frame to organise elements better
#frame = Frame(master=p, height = 200, width = 360, bg = "#d0efff")

nums = [[9,8,7],[6,5,4],[3,2,1],["#",0,"*"]]

for i in range (4):
    #configure rows and columns to resize window
    p.columnconfigure(i, weight=1, minsize=75)
    p.rowconfigure(i, weight=1, minsize=50)
    for j in range (3):
        frame = Frame(master=p, relief=SUNKEN, borderwidth=1)
        frame.grid(row=i, column=j)
        label = Label(master=frame, text=nums[i][j], bg="#d0efff")
        label.pack(padx=3, pady=3)


p.mainloop()