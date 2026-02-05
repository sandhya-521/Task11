import json
from datetime import datetime

FILE_NAME = "tasks.json"

def load_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

def add_task(tasks):
    title = input("Enter task title: ")
    priority = input("Enter priority (High/Medium/Low): ")
    due_date = input("Enter due date (YYYY-MM-DD): ")

    task = {
        "title": title,
        "priority": priority,
        "due_date": due_date,
        "status": "Pending",
        "created_on": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    tasks.append(task)
    save_tasks(tasks)
    print("✅ Task added successfully!")

def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    for index, task in enumerate(tasks, start=1):
        print(f"\nTask {index}")
        print(f"Title      : {task['title']}")
        print(f"Priority   : {task['priority']}")
        print(f"Due Date   : {task['due_date']}")
        print(f"Status     : {task['status']}")

def complete_task(tasks):
    view_tasks(tasks)
    try:
        task_no = int(input("\nEnter task number to mark as completed: ")) - 1
        tasks[task_no]["status"] = "Completed"
        save_tasks(tasks)
        print("🎉 Task marked as completed!")
    except (IndexError, ValueError):
        print("❌ Invalid task number")

def delete_task(tasks):
    view_tasks(tasks)
    try:
        task_no = int(input("\nEnter task number to delete: ")) - 1
        removed = tasks.pop(task_no)
        save_tasks(tasks)
        print(f"🗑 Task '{removed['title']}' deleted.")
    except (IndexError, ValueError):
        print("❌ Invalid task number")

def edit_task(tasks):
    view_tasks(tasks)
    try:
        task_no = int(input("\nEnter task number to edit: ")) - 1
        tasks[task_no]["title"] = input("New title: ")
        tasks[task_no]["priority"] = input("New priority: ")
        tasks[task_no]["due_date"] = input("New due date (YYYY-MM-DD): ")
        save_tasks(tasks)
        print("✏ Task updated successfully!")
    except (IndexError, ValueError):
        print("❌ Invalid task number")

def main_menu():
    tasks = load_tasks()

    while True:
        print("\n===== TO-DO LIST MENU =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Edit Task")
        print("5. Delete Task")
        print("6. Exit")

        choice = input("Choose an option (1-6): ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            edit_task(tasks)
        elif choice == "5":
            delete_task(tasks)
        elif choice == "6":
            print("👋 Exiting To-Do List. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    main_menu()
