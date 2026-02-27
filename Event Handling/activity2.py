from tkinter import *
from tkinter import messagebox
window = Tk()
window.title("Welcome to event handling")
window.geometry('350x200')
def msg():
    messagebox.showwarning("Alert","The virus is found!")
button = Button(window, text="Click Me", command=msg)
button.pack()
window.mainloop()