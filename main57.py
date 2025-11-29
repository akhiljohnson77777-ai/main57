from tkinter import Tk, Label, Entry, Text, Button, END 
from datetime import date

window = Tk()
window.title("Widgets")
window.geometry("500x300")

lbl = Label(text = "Hey There!", fg = "white", bg = "#072F5F", height = 1, width = 300)

namelbl = Label(text = "Full Name", bg = "#072F5F", height = 1, width = 100)
nameEntry = Entry()

def display():
    name = nameEntry.get()
    global message
    message = "Welcome to the Application! \nToday's date is: "
    greet = "Hello " + name +"\n"
    textBox.insert(END, greet)
    textBox.insert(END,message)
    textBox.insert(END, date.today())

textBox = Text(height = 3)


btn = Button(text = "Begin", fg = "white", bg = "#1261A0", command = display, height = 1)
lbl.pack()
namelbl.pack()
nameEntry.pack()
btn.pack()
textBox.pack()

window.mainloop()