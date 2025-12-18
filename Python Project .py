from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Student Management System")
root.geometry("600x450")
root.resizable(True, True)

students = []


def add_student():
    roll = roll_entry.get()
    name = name_entry.get()
    marks = marks_entry.get()

    if roll == "" or name == "" or marks == "":
        messagebox.showwarning("Input Error", "All fields are required")
        return

    students.append((roll, name, marks))
    listbox.insert(END, f"Roll: {roll} | Name: {name} | Marks: {marks}")
    clear_fields()
    messagebox.showinfo("Success", "Student added successfully")

def clear_fields():
    roll_entry.delete(0, END)
    name_entry.delete(0, END)
    marks_entry.delete(0, END)

def delete_student():
    selected = listbox.curselection()
    if not selected:
        messagebox.showwarning("Selection Error", "Select a student to delete")
        return
    index = selected[0]
    listbox.delete(index)
    students.pop(index)
    messagebox.showinfo("Deleted", "Student record deleted")

def update_student():
    selected = listbox.curselection()
    if not selected:
        messagebox.showwarning("Selection Error", "Select a student to update")
        return

    index = selected[0]
    roll = roll_entry.get()
    name = name_entry.get()
    marks = marks_entry.get()

    if roll == "" or name == "" or marks == "":
        messagebox.showwarning("Input Error", "All fields are required")
        return

    students[index] = (roll, name, marks)
    listbox.delete(index)
    listbox.insert(index, f"Roll: {roll} | Name: {name} | Marks: {marks}")
    clear_fields()
    messagebox.showinfo("Updated", "Student record updated")

def select_student(event):
    selected = listbox.curselection()
    if selected:
        index = selected[0]
        roll, name, marks = students[index]
        roll_entry.delete(0, END)
        name_entry.delete(0, END)
        marks_entry.delete(0, END)
        roll_entry.insert(0, roll)
        name_entry.insert(0, name)
        marks_entry.insert(0, marks)


Label(root, text="Student Management System", font=("Arial", 18, "bold")).pack(pady=10)

frame = Frame(root)
frame.pack(pady=10)

Label(frame, text="Roll No").grid(row=0, column=0, padx=10, pady=5)
roll_entry = Entry(frame)
roll_entry.grid(row=0, column=1)

Label(frame, text="Name").grid(row=1, column=0, padx=10, pady=5)
name_entry = Entry(frame)
name_entry.grid(row=1, column=1)

Label(frame, text="Marks").grid(row=2, column=0, padx=10, pady=5)
marks_entry = Entry(frame)
marks_entry.grid(row=2, column=1)

btn_frame = Frame(root)
btn_frame.pack(pady=10)

Button(btn_frame, text="Add", width=12, command=add_student).grid(row=0, column=0, padx=5)
Button(btn_frame, text="Update", width=12, command=update_student).grid(row=0, column=1, padx=5)
Button(btn_frame, text="Delete", width=12, command=delete_student).grid(row=0, column=2, padx=5)
Button(btn_frame, text="Clear", width=12, command=clear_fields).grid(row=0, column=3, padx=5)

listbox = Listbox(root, width=80, height=8)
listbox.pack(pady=10)
listbox.bind("<<ListboxSelect>>", select_student)

Button(root, text="Exit", width=15, command=root.destroy).pack(pady=10)

root.mainloop()