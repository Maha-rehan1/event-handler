from tkinter import *
from tkinter import messagebox
window= Tk()
window.title("Event Handlers and message boxes")
window.geometry('500x700')
def code(event):
    print("Yes the button was clicked")
b1 = Button(text="Click Me!!")
b1.bind('<Button-1>',code)

def keypress(event):
    print(event.char)
window.bind("<Key>",keypress)
def showmessage():
    messagebox.askquestion("Activity completed","We have learnt about different message boxes and event handlers today!!")

b2 = Button(text="Register",command=showmessage)
b1.pack()
b2.pack()
window.mainloop()