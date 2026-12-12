from tkinter import *
from datetime import date

window = Tk()
window.title("Getting started with widgets!")
window.geometry("500x500")

lbl = Label(text="Hi there!!",fg="red",bg="white",width=300,height=1)

name_lbl = Label(text="Enter your name:",bg="blue")
name_entry = Entry()

def display():
    name = name_entry.get()
    global message
    message = "Welcome to the application\n Today's date:"
    greet = "Hello!"+name+" Hope you are doing great\n"
    text_box.insert(END,greet)
    text_box.insert(END,message)
    text_box.insert(END,date.today())

text_box = Text(height=5)

btn = Button(text="Begin",fg="orange",bg="white",command=display)

lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()

window.mainloop()