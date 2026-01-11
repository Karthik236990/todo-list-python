import tkinter as tk
from tkinter import messagebox, simpledialog, ttk
import json
import os
from datetime import date

FILE_NAME = "tasks.json"

# ---------- DATA ----------
def load_tasks():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as f:
            json.dump([], f)
    with open(FILE_NAME, "r") as f:
        return json.load(f)

def save_tasks():
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=4)

# ---------- FUNCTIONS ----------
def refresh_list(filter_mode="ALL"):
    listbox.delete(0, tk.END)
    for task in tasks:
        if filter_mode == "COMPLETED" and not task["completed"]:
            continue
        if filter_mode == "PENDING" and task["completed"]:
            continue

        status = "✔" if task["completed"] else "✗"
        display = f'{status} [{task["priority"]}] {task["task"]} (Due: {task["due"]})'
        listbox.insert(tk.END, display)

    status_label.config(text=f"Total Tasks: {len(tasks)}")

def add_task():
    task = simpledialog.askstring("Task", "Enter task:")
    if not task:
        return

    priority = simpledialog.askstring("Priority", "High / Medium / Low:", initialvalue="Medium")
    due = simpledialog.askstring("Due Date", "YYYY-MM-DD (optional):", initialvalue=str(date.today()))

    tasks.append({
        "task": task,
        "completed": False,
        "priority": priority if priority else "Medium",
        "due": due if due else "N/A"
    })
    save_tasks()
    refresh_list()

def edit_task():
    try:
        index = listbox.curselection()[0]
        task = tasks[index]

        new_task = simpledialog.askstring("Edit Task", "Task:", initialvalue=task["task"])
        new_priority = simpledialog.askstring("Edit Priority", "Priority:", initialvalue=task["priority"])
        new_due = simpledialog.askstring("Edit Due Date", "Due:", initialvalue=task["due"])

        if new_task:
            task["task"] = new_task
            task["priority"] = new_priority
            task["due"] = new_due

        save_tasks()
        refresh_list()
    except IndexError:
        messagebox.showwarning("Warning", "Select a task")

def delete_task():
    try:
        index = listbox.curselection()[0]
        tasks.pop(index)
        save_tasks()
        refresh_list()
    except IndexError:
        messagebox.showwarning("Warning", "Select a task")

def toggle_complete():
    try:
        index = listbox.curselection()[0]
        tasks[index]["completed"] = not tasks[index]["completed"]
        save_tasks()
        refresh_list()
    except IndexError:
        messagebox.showwarning("Warning", "Select a task")

def clear_completed():
    global tasks
    tasks = [t for t in tasks if not t["completed"]]
    save_tasks()
    refresh_list()

def search_task():
    keyword = search_entry.get().lower()
    listbox.delete(0, tk.END)
    for task in tasks:
        if keyword in task["task"].lower():
            status = "✔" if task["completed"] else "✗"
            listbox.insert(tk.END, f'{status} [{task["priority"]}] {task["task"]}')

# ---------- UI ----------
root = tk.Tk()
root.title("Advanced To-Do List")
root.geometry("600x500")

tasks = load_tasks()

# Search
search_frame = tk.Frame(root)
search_frame.pack(pady=5)

search_entry = tk.Entry(search_frame, width=30)
search_entry.pack(side=tk.LEFT, padx=5)

tk.Button(search_frame, text="Search", command=search_task).pack(side=tk.LEFT)

# List
listbox = tk.Listbox(root, width=80, height=15)
listbox.pack(pady=10)

# Buttons
btn_frame = tk.Frame(root)
btn_frame.pack()

tk.Button(btn_frame, text="Add", width=12, command=add_task).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Edit", width=12, command=edit_task).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Delete", width=12, command=delete_task).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="Complete", width=12, command=toggle_complete).grid(row=0, column=3, padx=5)

tk.Button(btn_frame, text="All", width=12, command=lambda: refresh_list("ALL")).grid(row=1, column=0, pady=5)
tk.Button(btn_frame, text="Completed", width=12, command=lambda: refresh_list("COMPLETED")).grid(row=1, column=1)
tk.Button(btn_frame, text="Pending", width=12, command=lambda: refresh_list("PENDING")).grid(row=1, column=2)
tk.Button(btn_frame, text="Clear Done", width=12, command=clear_completed).grid(row=1, column=3)

# Status
status_label = tk.Label(root, text="")
status_label.pack(pady=5)

refresh_list()
root.mainloop()
