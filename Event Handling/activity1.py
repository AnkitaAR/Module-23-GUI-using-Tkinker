from tkinter import *
window = Tk()
window.title("Welcome to event handling")
window.geometry('350x200')
def handle_keypressed(event):
    print("Key pressed:", event.char)
window.bind('<Key>', handle_keypressed)
def handle_click(event):
    print("Button clicked!")
button = Button(window, text="Click Me")
button.pack()
button.bind('<Button-1>', handle_click)
window.mainloop()