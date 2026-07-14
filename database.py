import sqlite3

# connect to the database
conn = sqlite3.connect("school.db")

# Create a cursor
cursor = conn.cursor()

# Create admin table
cursor.execute("""
CREATE TABLE IF NOT EXISTS admin(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
""")

# Check if admin already exists
cursor.execute("SELECT * FROM admin WHERE username = ?", ("admin",))

if cursor.fetchone() is None:
    cursor.execute(
        "INSERT INTO admin(username,password) VALUES (?, ?)",
        ("admin", "1234")
    )
# save changes
conn.commit()
cursor.execute("""
CREATE TABLE IF NOT EXISTS student(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    admission_no TEXT UNIQUE,
    fullname TEXT,
    gender TEXT,
    age INTEGER,
    classname TEXT,
    phone TEXT
)
""")

conn.commit()

cursor.execute("""
CREATE TABLE IF NOT EXISTS subject(
    subject_code TEXT PRIMARY KEY,
    subject_name TEXT NOT NULL,
    class_name TEXT NOT NULL
)
""")

conn.commit()

cursor.execute("""
CREATE TABLE IF NOT EXISTS result(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    admission_no TEXT,
    subject_code TEXT,
    ca_score REAL,
    exam_score REAL,
    total REAL,
    grade TEXT
)
""")

conn.commit()
# Close connection
conn.close()