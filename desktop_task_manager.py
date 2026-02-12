import tkinter as tk
from tkinter import messagebox
import os

FILENAME = "tasks.txt"

# ---------- File Functions ----------
def load_tasks():
    if not os.path.exists(FILENAME):
        return []
    with open(FILENAME, "r") as file:
        return [task.strip() for task in file.readlines()]

def save_tasks(tasks):
    with open(FILENAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")

# ---------- Task Functions ----------
def add_task():
    task = entry.get()
    if task == "":
        messagebox.showwarning("Warning", "Task cannot be empty!")
        return
    listbox.insert(tk.END, task)
    save_tasks(listbox.get(0, tk.END))
    entry.delete(0, tk.END)

def delete_task():
    try:
        selected = listbox.curselection()
        listbox.delete(selected)
        save_tasks(listbox.get(0, tk.END))
    except:
        messagebox.showwarning("Warning", "Select a task first!")

# ---------- Main Window ----------
root = tk.Tk()
root.title("Nathan Modern Task Manager")
root.geometry("500x500")
root.configure(bg="#1e1e2f")  # Dark background

# ---------- Title ----------
title = tk.Label(
    root,
    text="Task Manager",
    font=("Helvetica", 22, "bold"),
    bg="#1e1e2f",
    fg="#ffffff"
)
title.pack(pady=20)

# ---------- Input Frame ----------
input_frame = tk.Frame(root, bg="#1e1e2f")
input_frame.pack(pady=10)

entry = tk.Entry(
    input_frame,
    width=30,
    font=("Helvetica", 12),
    bd=0,
    relief="flat"
)
entry.grid(row=0, column=0, padx=5)

add_button = tk.Button(
    input_frame,
    text="Add",
    font=("Helvetica", 10, "bold"),
    bg="#4CAF50",
    fg="white",
    activebackground="#45a049",
    width=8,
    command=add_task
)
add_button.grid(row=0, column=1, padx=5)

# ---------- List Frame ----------
list_frame = tk.Frame(root)
list_frame.pack(pady=20)

listbox = tk.Listbox(
    list_frame,
    width=45,
    height=10,
    font=("Helvetica", 12),
    bg="#2c2c3e",
    fg="white",
    selectbackground="#4CAF50",
    bd=0,
    highlightthickness=0
)
listbox.pack()

# ---------- Delete Button ----------
delete_button = tk.Button(
    root,
    text="Delete Selected",
    font=("Helvetica", 10, "bold"),
    bg="#e74c3c",
    fg="white",
    activebackground="#c0392b",
    width=15,
    command=delete_task
)
delete_button.pack(pady=10)

# ---------- Load Saved Tasks ----------
for task in load_tasks():
    listbox.insert(tk.END, task)

root.mainloop()
