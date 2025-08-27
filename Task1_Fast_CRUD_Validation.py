class Task:
    def __init__(self, task_id, title, description):
        self.task_id = task_id
        self.title = title
        self.description = description

    def __str__(self):
        return f"ID: {self.task_id} | Title: {self.title} | Description: {self.description}"

tasks = []
task_counter = 1

def create_task(title, description):
    global task_counter
    task = Task(task_counter, title, description)
    tasks.append(task)
    task_counter += 1
    print("✅ Task Created Successfully!\n")

def read_tasks():
    if not tasks:
        print("📭 No tasks available.\n")
    else:
        for task in tasks:
            print(task)
        print()

def update_task(task_id, new_title, new_description):
    for task in tasks:
        if task.task_id == task_id:
            task.title = new_title
            task.description = new_description
            print("🔄 Task Updated Successfully!\n")
            return
    print("❌ Task Not Found!\n")

def delete_task(task_id):
    global tasks
    tasks = [task for task in tasks if task.task_id != task_id]
    print("🗑️ Task Deleted Successfully!\n")

while True:
    print("===== Task Manager =====")
    print("1. Create Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        title = input("Enter task title: ")
        desc = input("Enter task description: ")
        create_task(title, desc)
    elif choice == "2":
        read_tasks()
    elif choice == "3":
        tid = int(input("Enter task ID to update: "))
        title = input("Enter new title: ")
        desc = input("Enter new description: ")
        update_task(tid, title, desc)
    elif choice == "4":
        tid = int(input("Enter task ID to delete: "))
        delete_task(tid)
    elif choice == "5":
        print("👋 Exiting...")
        break
    else:
        print("⚠️ Invalid choice\n")
