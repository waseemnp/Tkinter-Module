from tkinter import *
from tkinter import messagebox

def greetings():
    messagebox.showinfo("Greetings","Good Morning!"+username.get())

window=Tk()

window.title("First GUI Application")
window.geometry("600x400")
window.resizable(False,False)
username=StringVar()

L1=Label(text="First GUI Application",font=("Arial",20,"bold"))
L1.pack()

L2=Label(text="Enter username: ",font=("Arial",14,"bold"))
L2.pack()

E1=Entry(font=("Arial",14,"bold"),textvariable=username)
E1.pack()

B1=Button(text="Click Here!",font=("Arial",14,"bold"),command=greetings)
B1.pack()


window.mainloop()