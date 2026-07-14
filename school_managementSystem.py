from idlelib import sidebar
from tkinter import *
window = Tk()

window.title("School Management System")
window.geometry("1200x700")
window.config(bg="white")

title = Label(window,text="School Management System",
              fg="white",
              bg="#003366",
              font=("Arial", 24, "bold"),
              padx=10,)
title.pack()

sidebar = Frame(window,
                  bg="#1E1E1E",
                   width=250)
sidebar.pack(side=LEFT, fill=Y)


Button(sidebar,
       text="Student,",
            font=("Arial", 14),
            width=20,
).pack(pady=10)

Button(sidebar,
       text="Teacher,",
            font=("Arial", 14),
            width=20,
).pack(pady=10)


Button(sidebar,
       text="Result,",
            font=("Arial", 14),
            width=20,
).pack(pady=10)


Button(sidebar,
       text="Fees,",
            font=("Arial", 14),
            width=20,
).pack(pady=10)

content = Frame(window,
                bg="white")

content.pack(fill=BOTH, expand=True)

window.mainloop()