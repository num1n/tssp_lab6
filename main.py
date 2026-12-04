import json
import os
import tkinter as tk
from tkinter import messagebox

FILE_NAME = "tasks.json"
tasks = []


def refresh_list():
    """Оновлює список на екрані та рядок стану."""
    listbox.delete(0, tk.END)
    for i, task in enumerate(tasks):
        prefix = "[✓] " if task["done"] else "[  ] "
        listbox.insert(tk.END, prefix + task["text"])
        if task["done"]:
            listbox.itemconfig(i, fg="gray")
    done_count = sum(1 for t in tasks if t["done"])
    status_label.config(text=f"Завдань: {len(tasks)}, виконано: {done_count}")


def get_selected_index():
    """Повертає індекс вибраного завдання або None."""
    selection = listbox.curselection()
    if not selection:
        return None
    return selection[0]


def add_task(event=None):
    text = entry.get().strip()
    if text == "":
        messagebox.showwarning("Увага", "Введіть завдання!")
        return
    tasks.append({"text": text, "done": False})
    entry.delete(0, tk.END)
    refresh_list()


def delete_task():
    index = get_selected_index()
    if index is None:
        messagebox.showwarning("Увага", "Виберіть завдання для видалення!")
        return
    tasks.pop(index)
    refresh_list()


def toggle_done():
    index = get_selected_index()
    if index is None:
        messagebox.showwarning("Увага", "Виберіть завдання!")
        return
    tasks[index]["done"] = not tasks[index]["done"]
    refresh_list()


def save_tasks():
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r", encoding="utf-8") as f:
                tasks.extend(json.load(f))
        except (json.JSONDecodeError, OSError):
            messagebox.showwarning("Увага", "Не вдалося завантажити збережені завдання.")


def on_close():
    save_tasks()
    root.destroy()


root = tk.Tk()
root.title("To-Do List")
root.resizable(False, False)

frame = tk.Frame(root)
frame.pack(padx=10, pady=10)

listbox = tk.Listbox(frame, width=45, height=12)
listbox.pack(side=tk.LEFT)

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=listbox.yview)

entry = tk.Entry(root, width=48)
entry.pack(pady=5)
entry.bind("<Return>", add_task)

buttons = tk.Frame(root)
buttons.pack(pady=5)

add_button = tk.Button(buttons, text="Додати", width=12, command=add_task)
add_button.pack(side=tk.LEFT, padx=3)

done_button = tk.Button(buttons, text="Виконано", width=12, command=toggle_done)
done_button.pack(side=tk.LEFT, padx=3)

delete_button = tk.Button(buttons, text="Видалити", width=12, command=delete_task)
delete_button.pack(side=tk.LEFT, padx=3)

status_label = tk.Label(root, text="", anchor="w")
status_label.pack(fill=tk.X, padx=10, pady=(0, 8))

load_tasks()
refresh_list()
root.protocol("WM_DELETE_WINDOW", on_close)
root.mainloop()