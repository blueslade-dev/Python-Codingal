from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("600x600")
root.title("Denomination Calculator")

def topwin():
    topw = Tk()
    topw.geometry("300x300")
    topw.title("Calculator")
    denomination_entry = Entry()
    denomination_entry.place(x=120,y=20)
    global denomination     
    denomination = denomination_entry.get()
    try:
        if denomination.isdigit() == False:
            raise ValueError
        else:
            denomination = int(denomination)
    except ValueError:
        messagebox.showerror("Error","Invalid Number!")

    l1 = Label(text="2000",fg="blue",bg="green")
    l2 = Label(text="500",fg="blue",bg="green")
    l3 = Label(text="100",fg="blue",bg="green")
    l1.place(x=100,y=100)
    l2.place(x=100,y=150)
    l3.place(x=100,y=200)

    t1 = Text()
    t2 = Text()
    t3 = Text()
    t1.place(x=140,y=100)
    t2.place(x=140,y=150)
    t3.place(x=140,y=200)

    def calculator():
        notes2000 = denomination // 2000
        denomination%= 2000
        notes500 = denomination//500
        denomination%= 500
        notes100 = denomination//100
        denomination%=100

        t1.insert(END,notes2000)
        t2.insert(END,notes500)
        t3.insert(END,notes100)

    button = Button(text="Calculate",command=calculator,fg="grey",bg="black")
    button.place(x=130,y=250)

       

    topw.mainloop()    

def msg():
    msgBox = messagebox.showwarning("Confirmation","Would you like to proceed with the denomination calculation?")
    if msgBox == "ok":
        topwin()

root.mainloop()