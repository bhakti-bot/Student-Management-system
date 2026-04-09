import tkinter as tk
import json
from tkinter import mainloop
from tkinter import ttk

from numpy.ma.extras import row_stack

root = tk.Tk()
frame = tk.Frame(root, bg="#1e1e2f")

root.title("STUDENT MANAGEMENT SYSTEM")
root.geometry("500x500")
frame.pack(pady=5)
root.configure(background="black")


tk.Label(frame, text="ROLL NO : ", bg="black", fg="white").grid(row=0, column=0)
roll_entry = tk.Entry(frame)
roll_entry.grid(row=0, column=1)

tk.Label(frame, text="NAME : ", bg="black", fg="white").grid(row=1, column=0)
name_entry = tk.Entry(frame)
name_entry.grid(row=1, column=1)

tk.Label(frame, text="MARKS : ", bg="black", fg="white").grid(row=2, column=0)
marks_entry = tk.Entry(frame)
marks_entry.grid(row=2, column=1)

tk.Label(frame, text="GRADE : ", bg="black", fg="white").grid(row=3, column=0)
grade_entry = tk.Entry(frame)
grade_entry.grid(row=3, column=1)

result_label = tk.Label(frame, text="", bg="black", fg="white")
result_label.grid(row=20, column=0, columnspan=2)


def load_data():
    try:
        with (open("students.json", "r") as file):
            return json.load(file)
    except:
        return []

student_list = load_data()

def save_data(data):
    with open("students.json", "w") as file:
        json.dump(data, file, indent=4)

def clear_fields():
    roll_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    marks_entry.delete(0, tk.END)
    grade_entry.delete(0, tk.END)


def display():
    if not student_list:
        result_label.config(text="STUDENT LIST IS EMPTY")
    else:
        for i, s in enumerate(student_list):
            table.insert("","end", values=(s["roll_no"], s["name"], s["marks"], s["grade"]))

def add():
    roll_no = int(roll_entry.get())
    name = name_entry.get()
    marks = float(marks_entry.get())
    grade = grade_entry.get()

    student_dict = {"roll_no": roll_no, "name": name, "marks": marks, "grade": grade}
    student_list.append(student_dict)
    display()
    save_data(student_list)

    result_label.config(text="RECORD ADDED✅")
    clear_fields()

def dlt():
    roll_no = roll_entry.get()

    if roll_no == "":
        result_label.config(text="ENTER ROLL NO❕")
        return
    roll=int(roll_no)

    for s in student_list:
        if  s["roll_no"]== roll:
            student_list.remove(s)
            save_data(student_list)
            result_label.config(text="RECORD DELETED✅")
            display()
            clear_fields()
            return


def search():
    roll_no = roll_entry.get()

    if roll_no == "":
        result_label.config(text="ENTER ROLL NO❕")
        return

    roll=int(roll_no)

    for i, s in enumerate(student_list):
        if s["roll_no"] == roll:
            table.insert("", "end", values=(s["roll_no"], s["name"], s["marks"], s["grade"]))
            return
    result_label.config(text = "RECORD NOT FOUND❌")

def update():
    roll_no = roll_entry.get()

    if roll_no == "":
        result_label.config(text="ENTER ROLL NO OF RECORD TO BE UPDATED❕")
        return
    roll=int(roll_no)
    for s in student_list:
        if s["roll_no"] == roll:
            s["name"] = name_entry.get()
            s["marks"] = float(marks_entry.get())
            s["grade"] = grade_entry.get()
            save_data(student_list)

            result_label.config(text = "RECORD UPDATED✅")
            return
top_frame = tk.Frame(root)
top_frame.pack()

table_frame = tk.Frame(root)
table_frame.pack()

table = ttk.Treeview(table_frame , columns=("roll_no", "name", "marks", "grade"), show="headings")
table.heading("roll_no", text="ROLL NO")
table.heading("name", text="NAME")
table.heading("marks", text="MARKS")
table.heading("grade", text="GRADE")
table.grid(column=7, row=10, columnspan=2)

style = ttk.Style()
style.theme_use("default")
style.configure("Treeview", background="black", foreground="gray",rowheight=25 ,fieldbackground="black" )
style.configure("Treeview.Heading", background="#4CAF50", foreground="white")

scrollbar = tk.Scrollbar(table_frame, orient="vertical", command=table.yview)
table.configure(yscrollcommand=scrollbar.set)
scrollbar.grid(row=7, column=10, sticky="ns")

btn_frame = tk.Frame(top_frame)
btn_frame.pack()

tk.Button(btn_frame, text="ADD", command=add, bg="#4CAF50", fg="white", width=10).grid(row=0, column=4, padx=5)
tk.Button(btn_frame, text="DELETE" , command=dlt, bg="red", fg="white", width=10).grid(row=1, column=4, padx=5)
tk.Button(btn_frame, text="UPDATE", command=update, bg="yellow", fg="black", width=10).grid(row=2, column=4, padx=5)
tk.Button(btn_frame, text="SEARCH", command=search, bg="blue", fg="white", width=10).grid(row=3, column=4, padx=5)
tk.Button(btn_frame, text="SHOW", command=display, bg="purple", fg="white", width=10).grid(row=4, column=4, padx=5)


mainloop()

while True:
    print(
        "\nWHAT OPERATION YOU WANT TO DO : \n1.ADD NEW RECORD\n2.DELETE A RECORD\n3.UPDATE A RECORD\n4.SEARCH A RECORD\n5.DISPLAY ALL RECORDS\n6.EXIT")
    choice = int(input("ENTER YOUR CHOICE : "))

    match choice:
        case 1:
            while True:
                add()
                c = input("DO YOU WANT TO CONTINUE (yes/no) : ")
                if c.lower() != "yes":
                    break
        case 2:
            dlt()
        case 3:
            update()
        case 4:
            search()
        case 5:
            display()
        case 6:
            exit()
        case _:
            print("INVALID CHOICE")
















