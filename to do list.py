import tkinter as tk
from tkinter import messagebox

# ---------------- Save & Load ---------------- #

def load_tasks():
    try:
        with open("tasks.txt", "r") as file:
            for task in file.readlines():
                task_list.insert(tk.END, task.strip())
    except FileNotFoundError:
        pass

def save_tasks():
    tasks = task_list.get(0, tk.END)
    with open("tasks.txt", "w") as file:
        for t in tasks:
            file.write(t + "\n")

# ---------------- Functions ---------------- #

def add_task():
    task = task_entry.get()
    if task.strip() == "":
        messagebox.showwarning("Warning", "Please enter a task.")
        return

    task_list.insert(tk.END, task)
    task_entry.delete(0, tk.END)
    save_tasks()

def delete_task():
    selected = task_list.curselection()
    if not selected:
        messagebox.showwarning("Warning", "Please select a task to delete.")
        return

    task_list.delete(selected)
    save_tasks()

# ---------------- GUI ---------------- #

app = tk.Tk()
app.title("To-Do List App")
app.geometry("350x450")
app.config(bg="white")

title = tk.Label(app, text="To-Do List", font=("Arial", 20, "bold"), bg="white")
title.pack(pady=10)

task_entry = tk.Entry(app, font=("Arial", 14), width=25)
task_entry.pack(pady=10)

add_btn = tk.Button(app, text="Add Task", font=("Arial", 12), width=20, bg="#007bff", fg="white", command=add_task)
add_btn.pack(pady=5)

delete_btn = tk.Button(app, text="Delete Task", font=("Arial", 12), width=20, bg="red", fg="white", command=delete_task)
delete_btn.pack(pady=5)

task_list = tk.Listbox(app, font=("Arial", 14), width=30, height=15)
task_list.pack(pady=10)

# Load saved tasks on startup
load_tasks()

app.mainloop()