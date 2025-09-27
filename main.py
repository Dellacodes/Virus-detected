from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("200x200")

# Function for displaying warning messagae
# This will be called once the button is clicked
# messagebox.showwarning("Window Name", "Text to be displayed")
def msg():
    messagebox.showwarning("Alert", "Stop! Virus Found")

# Adding button
button = Button(root, text = "Scan for virus", command = msg)
button.place(x = 40, y = 80)

# main event loop
root.mainloop()