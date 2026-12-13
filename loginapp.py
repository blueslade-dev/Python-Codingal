from tkinter import *

root = Tk()
root.title("Login App")
root.geometry("400x400")

frame = Frame(master=root,height=200,width=360)

lbl1 = Label(frame,text="Name: ",fg="grey",bg="white",width=7)
lbl2 = Label(frame,text="Email ID: ",fg="grey",bg="white",width=7)
lbl3 = Label(frame,text="Password: ",fg="grey",bg="white",width=7)

name_entry = Entry(frame)
email_entry = Entry(frame)
pass_entry = Entry(frame,show="*")

def display():
    name = name_entry.get()
    greet = "Hello "+name+"! Thank you for creating an account!"
    message = "May you be happy with our services!"
    text_box.insert(END,greet)
    text_box.insert(END,message)

text_box = Text(fg="black",bg="white",font="Times")

btn = Button(text="Create Account",command=display,bg="blue",fg="yellow")

frame.place(x=40,y=0)
lbl1.place(x=40,y=30)
name_entry.place(x=100,y=30)
lbl2.place(x=40,y=60)
email_entry.place(x=100,y=60)
lbl3.place(x=40,y=90)
pass_entry.place(x=100,y=90)
text_box.place(x=40,y=200)
btn.place(x=80,y=110)

root.mainloop()