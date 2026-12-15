from tkinter import *
from datetime import date

root = Tk()

root.title("Workshop Participant Greeting")
root.geometry("400x400")

lbl1 = Label(text="WORKSHOP PARTICIPANT GREETING",fg="white",bg="blue",height=1,width=400)
lbl2 = Label(text="Enter your name:",fg="black",font="Times",bg="white",height=1)
name_entry = Entry()


def display():
    greet=f'Hello {name_entry.get()}!\n'
    msg='Thanks for the enrollment!'
    text_box.insert(END,greet)
    text_box.insert(END,msg)
    text_box.insert(END,f"\nToday's date: {date.today()}")

text_box = Text(height=6)


btn = Button(text="BEGIN",fg="darkblue",bg="grey",command=display,height=2,)

lbl1.pack()
lbl2.pack()
name_entry.pack()
btn.pack()
text_box.pack()

root.mainloop()