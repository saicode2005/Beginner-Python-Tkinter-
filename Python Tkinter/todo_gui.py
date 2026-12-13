#tkinter is used to create windows, buttons, text boxes

import tkinter as tk
from datetime import date

tasks = []

def add_task():
    task_text = task_entry.get()
    #entry.get() - gets the text entered in the input field
    if task_text:
        time_added = date.today()
        tasks.append(task_text)

        #The Listbox in Python is a graphical user interface (GUI) widget
        # used to display a list of textual items from which a user can
        # select one or more options. It is part of the tkinter library,
        # which is the standard GUI framework for Python. # Use tk.END to add to the bottom

        listbox.insert(tk.END, task_text)
        task_entry.delete(0, tk.END)
def delete_task():
    #listbox.curselection() gets the index of currently selected item in the listbox

    selected = listbox.curselection()
    if selected:
        listbox.delete(selected)


root = tk.Tk()
#tk.Tk() creates the main application window
root.configure(bg="#1e1e2f") #to add color to bg
title = tk.Label(
    root,
    text = "🧾 My To-Do List",
    font = ("Arial",18,"bold"),
    bg = "#1e1e2f",
    fg = "white"
)
title.pack(pady=10)

root.title("To-Do App")
root.geometry("400x400") #width*height

# entry = tk.Entry(root, width=40)
# entry.pack(pady=10)
task_entry = tk.Entry(
    root,
    font=("Arial",12),
    width=30,
    bg="white",
    fg="black"
)
task_entry.pack(pady=5)

# add_btn = tk.Button(root, text="Add Task", command=add_task)
#creates add task button
#command=add_task calls add_task when clicked
# add_btn.pack(pady=5)
add_btn = tk.Button(
    root,
    text="Add Task",
    bg="#4caf50",
    fg="white",
    font=("Arial",11,"bold"),
    width=15,
    command=add_task
)
add_btn.pack(pady=5)

# delete_btn = tk.Button(root, text="Delete Task", command=delete_task)
# delete_btn.pack(pady=5)
delete_btn = tk.Button(
    root,
    text="Delete Task",
    bg="#e74c3c",
    fg="white",
    font=("Arial",11,"bold"),
    width=15,
    command=delete_task
)
delete_btn.pack(pady=5)

# listbox = tk.Listbox(root, width=50)
# listbox.pack(pady=10)
#tk.Listbox() creates a scrollable list to display tasks
listbox = tk.Listbox(
    root,
    width=45,
    height=10,
    font=("Arial",11),
    bg="#2a2a3d",
    fg="white",
    selectbackground="#ff9f43",
    selectforeground="black"
)
listbox.pack(pady=10)

root.mainloop()





















