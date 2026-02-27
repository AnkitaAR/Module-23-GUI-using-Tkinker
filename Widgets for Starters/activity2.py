from datetime import date
from tkinter import *
import tkinter as tk
window = Tk()
window.title("GUI using Tkinter")
window.geometry('400x400')
label=Label(text="Hello World", fg="white",bg="blue",width=400)
label2=Label(text="Full Name", fg="white",bg="#304387")
name_entry=Entry()
label.pack()
label2.pack()
textbox=Text(height=5)
name_entry.pack()
def display():
    name=name_entry.get()
    global message
    message = "Welcome to Application \nToday date is: "
    greet="Hello "+name+"!\n"
    textbox.insert(END,greet)
    textbox.insert(END,message)
    textbox.insert(END,date.today())

button=Button(text="Begin",fg="white",bg="#1D2752",command=display)
button.pack()
textbox.pack()
window.mainloop()
