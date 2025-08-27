import os

class Task:
    def __init__(self, task_id, title, description):
        self.task_id = task_id
        self.title = title
        self.description = description

    def __str__(self):
        return f"ID: {self.task_id} | Title: {self.title} | Description: {self.description}"

tasks = []
task_counter = 1
file_name = "tasks.txt"

def load_tasks():
    global tasks, task_counter
    tasks = []
    if os.path.exists(file_name):
        with open(file_name, "r") as file:
            for line in file:
                tid, title, desc = line.strip().split(",", 2)
                tasks.append(Task(int(tid), title, desc))
        if tasks:
            task_counter = max(task.task_id for task in tasks) + 1

def save_tasks():
    with open(file_name, "w") as file:
        for task in tasks:
            file.write(f"{task.task_id},{task.title},{task.description}\n")

def create_task(title, desc):
    global task_counter
    task = Task(task_counter, title, desc)
    tasks.append(task)
    task_counter += 1
    save_tasks()
    print("✅ Task Created!\n")

def read_tasks():
    if not tasks:
        print("📭 No tasks available.\n")
    else:
        for task in tasks:
            print(task)
        print()

def update_task(tid, title, desc):
    for task in tasks:
        if task.task_id == tid:
            task.title, task.description = title, desc
            save_tasks()
            print("🔄 Task Updated!\n")
            return
    print("❌ Task not found!\n")

def delete_task(tid):
    global tasks
    tasks = [task for task in tasks if task.task_id != tid]
    save_tasks()
    print("🗑️ Task Deleted!\n")

def get_valid_task_id():
    while True:
        try:
            tid = int(input("Enter task ID to update: "))
            return tid
        except ValueError:
            print("⚠️ Invalid task ID. Please enter a valid number.")

# Load tasks from file when the program starts
load_tasks()

while True:
    print("===== Persistent Task Manager =====")
    print("1. Create Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        t = input("Enter task title: ")
        d = input("Enter task description: ")
        create_task(t, d)
    elif choice == "2":
        read_tasks()
    elif choice == "3":
        tid = get_valid_task_id()
        t = input("Enter new title: ")
        d = input("Enter new description: ")
        update_task(tid, t, d)
    elif choice == "4":
        tid = get_valid_task_id()
        delete_task(tid)
    elif choice == "5":
        print("👋 Exiting...")
        break
    else:
        print("⚠️ Invalid choice\n")
