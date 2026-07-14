from tkinter import *
from tkinter import ttk, messagebox
import sqlite3 


def clear_fields():
    code_entry.delete(0, END)
    name_entry.delete(0, END)
    class_entry.delete(0, END)

    code_entry.focus()

def delete_subject():
    code = code_entry.get()

    if code == "":
        messagebox.showerror("Error", "Enter Subject Code to delete!")
        return

    conn = sqlite3.connect("school.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM subject WHERE subject_code = ?", (code,))
    conn.commit()

    if cursor.rowcount > 0:
        messagebox.showinfo("Success", "Subject deleted successfully!")
        clear_fields()
        load_subject()
    else:
        messagebox.showinfo("Not Found", "No subject found with that code!")

    conn.close()

def search_subject():
    code = code_entry.get()

    if code == "":
        messagebox.showerror("Error", "Enter Subject Code to search!")
        return

    conn = sqlite3.connect("school.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT subject_code, subject_name, class_name
        FROM subject
        WHERE subject_code = ?
    """, (code,))

    rows = cursor.fetchall()

    tree.delete(*tree.get_children())

    if rows:
        for row in rows:
            tree.insert("", END, values=row)
    else:
        messagebox.showinfo("Not Found", "No subject found!")

    conn.close()

def update_subject():
    code = code_entry.get()
    name = name_entry.get()
    class_name = class_entry.get()

    if code == "" or name == "" or class_name == "":
        messagebox.showerror("Error", "All fields are required!")
        return

    conn = sqlite3.connect("school.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE subject
        SET subject_name = ?, class_name = ?
        WHERE subject_code = ?
    """, (name, class_name, code))

    conn.commit()

    if cursor.rowcount > 0:
        messagebox.showinfo("Success", "Subject updated successfully!")
        load_subject()
        clear_fields()
    else:
        messagebox.showinfo("Not Found", "No subject found with that code!")

    conn.close()


def load_subject():
    conn = sqlite3.connect('school.db')
    cursor = conn.cursor()

    cursor.execute("""
        SELECT subject_code, subject_name, class_name
        FROM subject
    """)
    rows = cursor.fetchall()
    tree.delete(*tree.get_children())

    for row in rows:
        tree.insert("",END, values=row)

    conn.close()

def save_subject():
    global code_entry, name_entry, class_entry, tree
    code = code_entry.get()
    name = name_entry.get()
    class_name = class_entry.get()

    if code == "" or name == "" or class_name == "":
        messagebox.showerror("Error", "All fields are required!")
        return

    conn = sqlite3.connect("school.db")
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO subject(subject_code, subject_name, class_name)
            VALUES (?, ?, ?)
        """, (code, name, class_name))

        conn.commit()
        messagebox.showinfo("Success", "Subject added successfully!")

        code_entry.delete(0, END)
        name_entry.delete(0, END)
        class_entry.delete(0, END)

        load_subject()

    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "Subject Code already exists!")

    conn.close()


def subject_window(dashboard):
    def back():
        window.destroy()
        dashboard.deiconify()

    global code_entry, name_entry, class_entry, tree

    window = Toplevel()
    window.title("Subject Management System")
    window.geometry("900x600")
    window.config(bg="white")

    title = Label(window,
                  text="Subject Management System",
                  font=("Arial", 22, "bold"),
                  bg="#1e3a8a",
                  fg="white",
                  pady=15
    )
    title.pack()

    form = Frame(window, bg="white")
    form.pack(pady=20)

    Label(form, text="Subject Code", font=("Arial", 12), bg="white").grid(row=0, column=0, padx=10, pady=10, sticky="w")
    code_entry = Entry(form, width=30)
    code_entry.grid(row=0, column=1, padx=10)

    Label(form, text="Subject Name", font=("Arial", 12), bg="white").grid(row=1, column=0, padx=10, pady=10, sticky="w")
    name_entry = Entry(form, width=30)
    name_entry.grid(row=1, column=1, padx=10)

    Label(form, text="Class", font=("Arial", 12), bg="white").grid(row=2, column=0, padx=10, pady=10, sticky="w")
    class_entry = Entry(form, width=30)
    class_entry.grid(row=2, column=1, padx=10)

    button_frame = Frame(window, bg="white")
    button_frame.pack(pady=10)

    Button(button_frame, text="Save", width=12, bg="green", fg="white", command=save_subject).grid(row=0, column=0, padx=5)

    Button(button_frame, text="Update", width=12, bg="blue", fg="white", command=update_subject).grid(row=0, column=1, padx=5)

    Button(button_frame, text="Delete", width=12, bg="red", fg="white", command=delete_subject).grid(row=0, column=2, padx=5)

    Button(button_frame, text="Search", width=12, command=search_subject).grid(row=0, column=3, padx=5)

    Button(button_frame, text="Clear", width=12, command=clear_fields).grid(row=0, column=5, padx=8)

    Button(
        button_frame,
        text="Back",
        command=back,
        bg="gray",
        fg="white",
        width=15,
        font=("Arial", 10, "bold")
    ).grid(row=0, column=4, padx=8)

    tree = ttk.Treeview(
        window,
        columns=("Code", "Name", "Class"),
        show="headings",
        height=12
    )

    tree.heading("Code", text="Subject Code")
    tree.heading("Name", text="Subject Name")
    tree.heading("Class", text="Class")

    tree.column("Code", width=150)
    tree.column("Name", width=250)
    tree.column("Class", width=150)

    tree.pack(pady=20, fill=BOTH, expand=True)

    load_subject()