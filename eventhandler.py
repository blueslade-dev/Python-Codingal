from tkinter import *

window = Tk()
window.title("Event Handler")
window.geometry("600x600")

def handle_keypress(event):
    '''Hello!'''
    print(event.char)

window.bind("<Key>",handle_keypress)

def handle_click(event):
    print("\nThis button was clicked")

button = Button(text="CLICK ME!!")
button2 = Button(text="Click me")
button.pack()
button2.pack()

def handle_click2(event):
    print("\nAnother button was clicked.")

button.bind("<Button-1>",handle_click)
button2.bind("<Button-1>",handle_click2)

window.mainloop()