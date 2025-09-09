import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# ---------------- Database Setup ----------------
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id TEXT,
    name TEXT,
    course TEXT,
    mode TEXT,
    instructor TEXT,
    duration TEXT,
    fee REAL,
    class_time TEXT
)
""")
conn.commit()

# ---------------- Functions ----------------
def add_student():
    if (entry_id.get() == "" or entry_name.get() == "" or entry_course.get() == ""):
        messagebox.showerror("Error", "Please fill in all required fields")
        return

    cursor.execute("INSERT INTO students (student_id, name, course, mode, instructor, duration, fee, class_time) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                   (entry_id.get(), entry_name.get(), entry_course.get(),
                    combo_mode.get(), entry_instructor.get(),
                    entry_duration.get(), entry_fee.get(),
                    entry_time.get()))
    conn.commit()
    messagebox.showinfo("Success", "Student added successfully")
    show_students()
    clear_fields()

def edit_student():
    selected = tree.focus()
    if not selected:
        messagebox.showerror("Error", "Please select a student to edit")
        return

    values = tree.item(selected, "values")
    student_db_id = values[0]

    cursor.execute("""
        UPDATE students SET 
        student_id=?, name=?, course=?, mode=?, instructor=?, duration=?, fee=?, class_time=? 
        WHERE id=?
    """, (entry_id.get(), entry_name.get(), entry_course.get(),
          combo_mode.get(), entry_instructor.get(),
          entry_duration.get(), entry_fee.get(),
          entry_time.get(), student_db_id))
    conn.commit()
    messagebox.showinfo("Success", "Student updated successfully")
    show_students()
    clear_fields()

def delete_student():
    selected = tree.focus()
    if not selected:
        messagebox.showerror("Error", "Please select a student to delete")
        return

    values = tree.item(selected, "values")
    student_db_id = values[0]

    confirm = messagebox.askyesno("Confirm", "Are you sure you want to delete this student?")
    if confirm:
        cursor.execute("DELETE FROM students WHERE id=?", (student_db_id,))
        conn.commit()
        show_students()
        clear_fields()
        messagebox.showinfo("Deleted", "Student deleted successfully")

def show_students():
    for row in tree.get_children():
        tree.delete(row)

    cursor.execute("SELECT * FROM students")
    for student in cursor.fetchall():
        tree.insert("", tk.END, values=student)

def clear_fields():
    entry_id.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    entry_course.delete(0, tk.END)
    combo_mode.set("")
    entry_instructor.delete(0, tk.END)
    entry_duration.delete(0, tk.END)
    entry_fee.delete(0, tk.END)
    entry_time.delete(0, tk.END)

def select_student(event):
    selected = tree.focus()
    if not selected:
        return
    values = tree.item(selected, "values")
    clear_fields()
    entry_id.insert(0, values[1])
    entry_name.insert(0, values[2])
    entry_course.insert(0, values[3])
    combo_mode.set(values[4])
    entry_instructor.insert(0, values[5])
    entry_duration.insert(0, values[6])
    entry_fee.insert(0, values[7])
    entry_time.insert(0, values[8])

# ---------------- GUI ----------------
root = tk.Tk()
root.title("Student Management System")
root.geometry("950x550")

# Input Frame
frame = tk.Frame(root, padx=10, pady=10)
frame.pack(side=tk.TOP, fill=tk.X)

tk.Label(frame, text="Student ID:").grid(row=0, column=0, sticky="w")
entry_id = tk.Entry(frame)
entry_id.grid(row=0, column=1)

tk.Label(frame, text="Name:").grid(row=0, column=2, sticky="w")
entry_name = tk.Entry(frame)
entry_name.grid(row=0, column=3)

tk.Label(frame, text="Course:").grid(row=1, column=0, sticky="w")
entry_course = tk.Entry(frame)
entry_course.grid(row=1, column=1)

tk.Label(frame, text="Mode:").grid(row=1, column=2, sticky="w")
combo_mode = ttk.Combobox(frame, values=["Online", "Onsite"])
combo_mode.grid(row=1, column=3)

tk.Label(frame, text="Instructor:").grid(row=2, column=0, sticky="w")
entry_instructor = tk.Entry(frame)
entry_instructor.grid(row=2, column=1)

tk.Label(frame, text="Duration:").grid(row=2, column=2, sticky="w")
entry_duration = tk.Entry(frame)
entry_duration.grid(row=2, column=3)

tk.Label(frame, text="Fee:").grid(row=3, column=0, sticky="w")
entry_fee = tk.Entry(frame)
entry_fee.grid(row=3, column=1)

tk.Label(frame, text="Class Time:").grid(row=3, column=2, sticky="w")
entry_time = tk.Entry(frame)
entry_time.grid(row=3, column=3)

# Buttons
btn_frame = tk.Frame(root, pady=10)
btn_frame.pack()

tk.Button(btn_frame, text="Add Student", width=15, command=add_student).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Edit Student", width=15, command=edit_student).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Delete Student", width=15, command=delete_student).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="Clear Fields", width=15, command=clear_fields).grid(row=0, column=3, padx=5)

# Student Table
columns = ("id", "student_id", "name", "course", "mode", "instructor", "duration", "fee", "class_time")
tree = ttk.Treeview(root, columns=columns, show="headings", height=15)

for col in columns:
    tree.heading(col, text=col.capitalize())
    tree.column(col, width=100)

tree.pack(fill=tk.BOTH, expand=True)
tree.bind("<ButtonRelease-1>", select_student)

show_students()

root.mainloop()
