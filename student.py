from tkinter import *
from tkinter import ttk, messagebox
import sqlite3




def load_students():
    conn = sqlite3.connect("school.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT admission_no, fullname, gender, age, classname, phone
        FROM student
    """)

    rows = cursor.fetchall()

    tree.delete(*tree.get_children())

    for row in rows:
        tree.insert("", END, values=row)

    conn.close()


def save_student():
    conn = sqlite3.connect("school.db")
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO student
            (admission_no, fullname, gender, age, classname, phone)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            admission_entry.get(),
            fullname_entry.get(),
            gender_entry.get(),
            age_entry.get(),
            class_entry.get(),
            phone_entry.get()
        ))

        conn.commit()

        messagebox.showinfo("Success", "Student record saved successfully!")

        admission_entry.delete(0, END)
        fullname_entry.delete(0, END)
        gender_entry.delete(0, END)
        age_entry.delete(0, END)
        class_entry.delete(0, END)
        phone_entry.delete(0, END)

        load_students()

    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "Admission Number already exists!")

    conn.close()

def select_student(event):
    select = tree.focus()

    if not select:
        return
    values = tree.item(select,"values")

    admission_entry.delete(0, END)
    fullname_entry.delete(0, END)
    gender_entry.delete(0, END)
    age_entry.delete(0, END)
    class_entry.delete(0, END)
    phone_entry.delete(0, END)

    admission_entry.insert(0, values[0])
    fullname_entry.insert(0, values[1])
    gender_entry.insert(0, values[2])
    age_entry.insert(0, values[3])
    class_entry.insert(0, values[4])
    phone_entry.insert(0, values[5])

def update_student():
    if admission_entry.get() == "":
        messagebox.showwarning("Warning", "Please select a student first!")
        return

    conn = sqlite3.connect("school.db")
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE student
    SET fullname = ?, 
        gender = ?, 
        age = ?,
        classname = ?,
        phone = ?
        WHERE admission_no = ?
    """, (
        fullname_entry.get(),
        gender_entry.get(),
        age_entry.get(),
        class_entry.get(),
        phone_entry.get(),
        admission_entry.get(),
    ))
    conn.commit()

    if cursor.rowcount == 0:
        messagebox.showwarning("Not Found", "No student record found to update.")
    else:
        messagebox.showinfo("Success", "Student record updated successfully!")
    conn.close()


    load_students()

def delete_student():
    if admission_entry.get() == "":
        messagebox.showwarning("Warning", "Please select a student first!")
        return

    answer = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this student?"
    )
    if answer:

        conn = sqlite3.connect("school.db")
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM student WHERE admission_no = ?",
            (admission_entry.get(),)
        )

        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Student record deleted successfully!")

        admission_entry.delete(0, END)
        fullname_entry.delete(0, END)
        gender_entry.delete(0, END)
        age_entry.delete(0, END)
        class_entry.delete(0, END)
        phone_entry.delete(0, END)

        load_students()

def search_student():
    conn = sqlite3.connect("school.db")
    cursor = conn.cursor()

    keyword = search_entry.get()

    cursor.execute("""
        SELECT admission_no, fullname, gender, age, classname, phone
        FROM student
        WHERE admission_no LIKE ?
           OR fullname LIKE ?
    """,(
        "%" + keyword + "%",
        "%" + keyword + "%"
    ))

    rows = cursor.fetchall()

    tree.delete(*tree.get_children())

    for row in rows:
        tree.insert("", END, values=row)

    conn.close()



def student_window(dashboard):
    global admission_entry
    global fullname_entry
    global gender_entry
    global age_entry
    global class_entry
    global phone_entry
    global search_entry
    global tree




    window = Toplevel()

    def back():
        window.destroy()
        dashboard.deiconify()

    window.title("Student Management System")
    window.geometry("1100x700")
    window.configure(bg="#f4f6f9")
    window.resizable(False, False)

    # ===================== TITLE =====================
    title = Label(
        window,
        text="STUDENT MANAGEMENT SYSTEM",
        font=("Arial", 20, "bold"),
        bg="#1f4e79",
        fg="white",
        pady=10
    )
    title.pack(fill=X)

    # ===================== STUDENT DETAILS =====================
    details_frame = LabelFrame(
        window,
        text="Student Details",
        font=("Arial", 12, "bold"),
        padx=15,
        pady=15,
        bg="white"
    )
    details_frame.pack(fill=X, padx=15, pady=10)

    Label(details_frame, text="Admission No", bg="white").grid(row=0, column=0, padx=10, pady=8, sticky=W)
    admission_entry = Entry(details_frame, width=25)
    admission_entry.grid(row=0, column=1, padx=10)

    Label(details_frame, text="Gender", bg="white").grid(row=0, column=2, padx=10, pady=8, sticky=W)
    gender_entry = Entry(details_frame, width=25)
    gender_entry.grid(row=0, column=3, padx=10)

    Label(details_frame, text="Full Name", bg="white").grid(row=1, column=0, padx=10, pady=8, sticky=W)
    fullname_entry = Entry(details_frame, width=25)
    fullname_entry.grid(row=1, column=1, padx=10)

    Label(details_frame, text="Age", bg="white").grid(row=1, column=2, padx=10, pady=8, sticky=W)
    age_entry = Entry(details_frame, width=25)
    age_entry.grid(row=1, column=3, padx=10)

    Label(details_frame, text="Class", bg="white").grid(row=2, column=0, padx=10, pady=8, sticky=W)
    class_entry = Entry(details_frame, width=25)
    class_entry.grid(row=2, column=1, padx=10)

    Label(details_frame, text="Phone", bg="white").grid(row=2, column=2, padx=10, pady=8, sticky=W)
    phone_entry = Entry(details_frame, width=25)
    phone_entry.grid(row=2, column=3, padx=10)

    # ===================== SEARCH =====================
    search_frame = LabelFrame(
        window,
        text="Search Student",
        font=("Arial", 12, "bold"),
        padx=10,
        pady=10,
        bg="white"
    )
    search_frame.pack(fill=X, padx=15)

    Label(search_frame, text="Search:", bg="white").pack(side=LEFT, padx=10)

    search_entry = Entry(search_frame, width=40)
    search_entry.pack(side=LEFT, padx=10)

    Button(
        search_frame,
        text="Search",
        command=search_student,
        bg="orange",
        fg="white",
        width=12
    ).pack(side=LEFT)

    # ===================== BUTTONS =====================
    button_frame = Frame(window, bg="#f4f6f9")
    button_frame.pack(pady=15)

    Button(
        button_frame,
        text="Save",
        command=save_student,
        bg="green",
        fg="white",
        width=15,
        font=("Arial", 10, "bold")
    ).grid(row=0, column=0, padx=8)

    Button(
        button_frame,
        text="Update",
        command=update_student,
        bg="#007ACC",
        fg="white",
        width=15,
        font=("Arial", 10, "bold")
    ).grid(row=0, column=1, padx=8)

    Button(
        button_frame,
        text="Delete",
        command=delete_student,
        bg="red",
        fg="white",
        width=15,
        font=("Arial", 10, "bold")
    ).grid(row=0, column=2, padx=8)

    Button(
        button_frame,
        text="Refresh",
        command=load_students,
        bg="purple",
        fg="white",
        width=15,
        font=("Arial", 10, "bold")
    ).grid(row=0, column=3, padx=8)

    Button(
        button_frame,
        text="Back",
        command=back,
        bg="gray",
        fg="white",
        width=15,
        font=("Arial", 10, "bold")
    ).grid(row=0, column=4, padx=8)

    # ===================== TABLE =====================
    table_frame = LabelFrame(
        window,
        text="Student Records",
        font=("Arial", 12, "bold"),
        bg="white"
    )
    table_frame.pack(fill=BOTH, expand=True, padx=15, pady=10)

    scrollbar = Scrollbar(table_frame)
    scrollbar.pack(side=RIGHT, fill=Y)

    tree = ttk.Treeview(
        table_frame,
        columns=("Admission", "Name", "Gender", "Age", "Class", "Phone"),
        show="headings",
        yscrollcommand=scrollbar.set
    )

    scrollbar.config(command=tree.yview)

    tree.heading("Admission", text="Admission No")
    tree.heading("Name", text="Full Name")
    tree.heading("Gender", text="Gender")
    tree.heading("Age", text="Age")
    tree.heading("Class", text="Class")
    tree.heading("Phone", text="Phone")

    tree.column("Admission", width=140)
    tree.column("Name", width=220)
    tree.column("Gender", width=90)
    tree.column("Age", width=70)
    tree.column("Class", width=120)
    tree.column("Phone", width=150)

    tree.pack(fill=BOTH, expand=True)

    tree.bind("<<TreeviewSelect>>", select_student)

    load_students()