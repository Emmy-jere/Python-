from tkinter import *
from tkinter import ttk, messagebox
import sqlite3


def clear_fields():
    admission_entry.delete(0, END)
    subject_entry.delete(0, END)
    ca_entry.delete(0, END)
    exam_entry.delete(0, END)
    admission_entry.focus()


def load_results():
    conn = sqlite3.connect("school.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT admission_no, subject_code, ca_score,
               exam_score, total, grade
        FROM result
    """)

    rows = cursor.fetchall()

    tree.delete(*tree.get_children())

    for row in rows:
        tree.insert("", END, values=row)

    conn.close()


def save_result():
    admission = admission_entry.get()
    subject = subject_entry.get()
    ca = ca_entry.get()
    exam = exam_entry.get()

    if admission == "" or subject == "" or ca == "" or exam == "":
        messagebox.showerror("Error", "All fields are required!")
        return

    try:
        ca = float(ca)
        exam = float(exam)
    except ValueError:
        messagebox.showerror("Error", "CA and Exam must be numbers!")
        return

    total = ca + exam

    if total >= 70:
        grade = "A"
    elif total >= 60:
        grade = "B"
    elif total >= 50:
        grade = "C"
    elif total >= 45:
        grade = "D"
    else:
        grade = "F"

    conn = sqlite3.connect("school.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO result
        (admission_no, subject_code, ca_score,
        exam_score, total, grade)
        VALUES(?,?,?,?,?,?)
    """, (admission, subject, ca, exam, total, grade))

    conn.commit()
    conn.close()

    messagebox.showinfo("Success", "Result saved successfully!")

    clear_fields()
    load_results()


def update_result():

    admission = admission_entry.get()

    if admission == "":
        messagebox.showerror("Error", "Enter Admission Number!")
        return

    subject = subject_entry.get()
    ca = float(ca_entry.get())
    exam = float(exam_entry.get())

    total = ca + exam

    if total >= 70:
        grade = "A"
    elif total >= 60:
        grade = "B"
    elif total >= 50:
        grade = "C"
    elif total >= 45:
        grade = "D"
    else:
        grade = "F"

    conn = sqlite3.connect("school.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE result
        SET subject_code=?,
            ca_score=?,
            exam_score=?,
            total=?,
            grade=?
        WHERE admission_no=?
    """, (subject, ca, exam, total, grade, admission))

    conn.commit()

    if cursor.rowcount > 0:
        messagebox.showinfo("Success", "Result updated successfully!")
    else:
        messagebox.showinfo("Not Found", "No record found!")

    conn.close()

    clear_fields()
    load_results()


def delete_result():

    admission = admission_entry.get()

    if admission == "":
        messagebox.showerror("Error", "Enter Admission Number!")
        return

    conn = sqlite3.connect("school.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM result WHERE admission_no=?",
        (admission,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        messagebox.showinfo("Success", "Result deleted successfully!")
    else:
        messagebox.showinfo("Not Found", "No record found!")

    conn.close()

    clear_fields()
    load_results()


def search_result():

    admission = admission_entry.get()

    if admission == "":
        messagebox.showerror("Error", "Enter Admission Number!")
        return

    conn = sqlite3.connect("school.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT admission_no,
               subject_code,
               ca_score,
               exam_score,
               total,
               grade
        FROM result
        WHERE admission_no=?
    """, (admission,))

    rows = cursor.fetchall()

    tree.delete(*tree.get_children())

    for row in rows:
        tree.insert("", END, values=row)

    if len(rows) == 0:
        messagebox.showinfo("Search", "No record found.")

    conn.close()


def select_result(event):

    selected = tree.focus()

    if selected == "":
        return

    values = tree.item(selected, "values")

    clear_fields()

    admission_entry.insert(0, values[0])
    subject_entry.insert(0, values[1])
    ca_entry.insert(0, values[2])
    exam_entry.insert(0, values[3])

def result_window(dashboard):
    global admission_entry, subject_entry, ca_entry, exam_entry, tree

    window = Toplevel()

    def back():
        window.destroy()
        dashboard.deiconify()

    window.title("Result Management System")
    window.geometry("950x650")
    window.config(bg="white")

    title = Label(
        window,
        text="Result Management System",
        font=("Arial", 22, "bold"),
        bg="#1E3A8A",
        fg="white",
        pady=15
    )
    title.pack(fill=X)

    form = Frame(window, bg="white")
    form.pack(pady=20)

    Label(form, text="Admission No", bg="white").grid(row=0, column=0, padx=10, pady=5, sticky="w")
    admission_entry = Entry(form, width=25)
    admission_entry.grid(row=0, column=1)

    Label(form, text="Subject Code", bg="white").grid(row=1, column=0, padx=10, pady=5, sticky="w")
    subject_entry = Entry(form, width=25)
    subject_entry.grid(row=1, column=1)

    Label(form, text="CA Score", bg="white").grid(row=2, column=0, padx=10, pady=5, sticky="w")
    ca_entry = Entry(form, width=25)
    ca_entry.grid(row=2, column=1)

    Label(form, text="Exam Score", bg="white").grid(row=3, column=0, padx=10, pady=5, sticky="w")
    exam_entry = Entry(form, width=25)
    exam_entry.grid(row=3, column=1)

    button_frame = Frame(window, bg="white")
    button_frame.pack(pady=10)

    Button(button_frame, text="Save",
           width=12, bg="green", fg="white",
           command=save_result).grid(row=0, column=0, padx=5)

    Button(button_frame, text="Update",
           width=12, bg="blue", fg="white",
           command=update_result).grid(row=0, column=1, padx=5)

    Button(button_frame, text="Delete",
           width=12, bg="red", fg="white",
           command=delete_result).grid(row=0, column=2, padx=5)

    Button(button_frame, text="Search",
           width=12,
           command=search_result).grid(row=0, column=3, padx=5)

    Button(button_frame, text="Clear",
           width=12,
           command=clear_fields).grid(row=0, column=4, padx=5)

    Button(button_frame,
           text="Back",
           width=12,
           bg="gray",
           fg="white",
           command=back).grid(row=0, column=5, padx=5)

    tree = ttk.Treeview(
        window,
        columns=("Admission", "Subject", "CA", "Exam", "Total", "Grade"),
        show="headings",
        height=12
    )

    tree.heading("Admission", text="Admission No")
    tree.heading("Subject", text="Subject Code")
    tree.heading("CA", text="CA Score")
    tree.heading("Exam", text="Exam Score")
    tree.heading("Total", text="Total")
    tree.heading("Grade", text="Grade")

    tree.column("Admission", width=120)
    tree.column("Subject", width=120)
    tree.column("CA", width=80)
    tree.column("Exam", width=80)
    tree.column("Total", width=80)
    tree.column("Grade", width=80)

    tree.pack(fill=BOTH, expand=True, padx=20, pady=20)

    tree.bind("<<TreeviewSelect>>", select_result)

    load_results()


