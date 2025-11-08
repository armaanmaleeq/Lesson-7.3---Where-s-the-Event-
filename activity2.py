from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Alert Messagebox")
root.geometry("200x180")

def msg():
    messagebox.showwarning("Alert", "Stop! Virus found!")
    
btn = Button(root, text="Scan for Virus", command=msg)
btn.place(x=50, y=50)

root.mainloop()