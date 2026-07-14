from tkinter import *
from tkinter import messagebox
import sqlite3
from dashboard import dashboard

def login():

     username = username_entry.get()
     password = password_entry.get()

     conn = sqlite3.connect("school.db")
     cursor = conn.cursor()

     cursor.execute(
         "SELECT * FROM admin WHERE username = ? AND password = ?",
   (username, password)
     )

     result = cursor.fetchone()

     conn.close()

     if result:
         messagebox.showinfo("Success", "Login Successful",)
         window.withdraw()
         dashboard(window)

     else:
         messagebox.showerror("Error", "Wrong Username or Password")

def forgot_password():
    root = Toplevel(window)
    root.title("Forgot Password")
    root.geometry("350x250")
    root.resizable(False, False)

    Label(
        root,
        text="Reset Password",
        font=("Arial", 16, "bold")
    ).pack(pady=10)

    Label(root, text="Username").pack()

    user_entry = Entry(root, width=30)
    user_entry.pack(pady=5)

    Label(root, text="New Password").pack()

    new_pass = Entry(root, width=30, show="*")
    new_pass.pack(pady=5)

    def reset():
        username = user_entry.get()
        password = new_pass.get()

        conn = sqlite3.connect("school.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM admin WHERE username=?",
      (username,)

        )

        if cursor.fetchone():
            cursor.execute(
                "UPDATE admin SET password=? WHERE username=?",
                (password, username)
            )
            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Password Changed Successfully!"
            )
            root.destroy()
        else:
            conn.close()
            messagebox.showerror(
                "Error",
                "Username not found!"
            )

    Button(
        root,
        text="Reset Password",
        bg="green",
        fg="white",
        command=reset
    ).pack(pady=15)


window = Tk()
window.title("School Management System")
window.geometry("600x400")
window.resizable(False,False)
window.configure(background="white")

# ======== Login Frame ==========
title = Label(window,
              text="School Management System",
              font=("Arial", 22, "bold"),
              fg="navy",
              bg="white"
)
title.pack(pady=20)

# ======= Login Frame =========
login_frame = Frame(window,bg="white")
login_frame.pack()

# Username
Label(login_frame,
      text="Username",
      font=("Arial", 12),
      bg="white",
).grid(row=0, column=0, padx=10,pady=10, sticky="w")

username_entry = Entry(login_frame, width=30)
username_entry.grid(row=0, column=1)

# password
Label(login_frame,
      text="Password",
      font=("Arial", 12),
      bg="white",
).grid(row=1, column=0, padx=10, pady=10, sticky="w")

password_entry = Entry(login_frame, width=30, show="*")
password_entry.grid(row=1, column=1)

Button(window,
       text="Login",
       width=20,
       bg="green",
       fg="white",
       font=("Arial", 12),
       command=login,
).pack(pady=20)

Button(
    window,
    text="Forgot Password?",
    fg="blue",
    bg="white",
    cursor="hand2",
    relief=FLAT,
    command=forgot_password
).pack()

window.mainloop()




