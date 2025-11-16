from tkinter import *

root = Tk()
root.geometry("400x400")
root.title("Password Strength Checker App")

l1 = Label(text="Enter in your password", bg="white")
e1 = Entry(show="*")

def check():
    passwordlen = len(e1.get())

    if passwordlen <= 5:
        strength = "Weak"
        color = "red"
    elif passwordlen >=6 and passwordlen <= 8:
        strength = "Medium"
        color = "yellow"
    elif passwordlen >= 9 and passwordlen <=12:
        strength = "Strong"
        color = "light green"
    else:
        strength = "Very Strong"
        color = "dark green"

    textbox.insert(END, "\n"+strength)
    root.configure(bg=color)

textbox = Text(bg="black", fg="white")

btn = Button(text="Check", command=check, bg="white")

l1.place(x=75, y=40)
e1.place(x=225, y=40)
btn.place(x=175, y=100)
textbox.place(x=0, y=250)

root.mainloop()