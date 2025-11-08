from tkinter import *

window = Tk()
window.title("Event Handler")
window.geometry("100x100")

def key_handler(event):
    """Print the key that is being pressed"""
    print(event.char)

window.bind("<Key>", key_handler)

btn = Button(text="Click Me")
btn.pack()

def click_handler(event):
    print("\nThe button was clicked")

btn.bind("<Button-1>", click_handler)

window.mainloop()

