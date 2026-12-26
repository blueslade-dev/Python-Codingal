from tkinter import *

window = Tk()
window.geometry("500x500")
window.title("First window")

def open_topwindow():
    topwindow = Tk()
    topwindow.geometry("150x150")
    topwindow.title("Second Window(Top)")
    lbl1 = Label(text="Hi!",master=topwindow,width=10,height=2)
    lbl1.place(x=20,y=20)

    topwindow.mainloop()

btn = Button(command=open_topwindow,text="Open top window",fg="blue",bg="yellow")

btn.place(x=50,y=30)

window.mainloop()