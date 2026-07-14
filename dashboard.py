from tkinter import *

from student import student_window
from subject import subject_window
from result import result_window



def dashboard(login_window):

    window = Toplevel(login_window)
    window.title("School Management System")
    window.geometry("900x600")
    window.config(bg="white")

    def open_student():
        window.withdraw()
        student_window(window)


    def open_subject():
     window.withdraw()
     subject_window(window)

    def open_result():
        window.withdraw()
        result_window(window)

    def logout():
        window.destroy()
        login_window.deiconify()

    title = Label(window, text="School Management System",
                  bg="#1E3A8A",
                  fg="white",
                  font=("Arial", 22, "bold"),
                  pady=15
    )

    title.pack(fill=X)

    Button(window,
           text="Student Management System",
           font=("Arial", 14),
           width=25,
           height=2,
           command=open_student,
    ).pack(pady=10)

    Button(window,
           text="Subject Management",
           font=("Arial", 14),
           width=25,
           height=2,
           command=open_subject,
    ).pack(pady=10)

    Button(window,
           text="Result Management",
           font=("Arial", 14),
           width=25,
           height=2,
           command=open_result,
    ).pack(pady=10)

    Button(window,
           text="Logout",
           font=("Arial", 14),
           width=25,
           height=2,
           bg="red",
           fg="white",
           command=logout,
    ).pack(pady=10)

