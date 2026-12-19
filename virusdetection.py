from tkinter import *
from tkinter import messagebox

window = Tk()
window.title("Virus Detection")
window.geometry("500x500")

def msg():
    messagebox.showwarning("Alert","Virus Found!")

button = Button(text="Scan for Virus",command=msg)
button.place(x=100,y=100)

window.mainloop()