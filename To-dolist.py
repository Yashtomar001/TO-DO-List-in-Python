import json
import os

FILE_NAME = "tasks.json"

def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

def show_tasks(tasks):
    print("\n--- YOUR TASKS ---")
    if not tasks:
        print("No tasks yet!")
    else:
        for index, task in enumerate(tasks, start=1):
            status = "✓" if task["done"] else " "
            print(f"{index}. [{status}] {task['title']}")
    print("------------------")

def main():
    tasks = load_tasks()

    while True:
        print("\n1. View Tasks  2. Add Task  3. Mark Done  4. Delete Task  5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            show_tasks(tasks)

        elif choice == "2":
            title = input("Enter task description: ").strip()
            if title:
                tasks.append({"title": title, "done": False})
                save_tasks(tasks)
                print("Task added!")

        elif choice == "3":
            show_tasks(tasks)
            try:
                idx = int(input("Enter task number to mark done: ")) - 1
                tasks[idx]["done"] = True
                save_tasks(tasks)
                print("Task updated!")
            except (ValueError, IndexError):
                print("Invalid task number.")

        elif choice == "4":
            show_tasks(tasks)
            try:
                idx = int(input("Enter task number to delete: ")) - 1
                removed = tasks.pop(idx)
                save_tasks(tasks)
                print(f"Deleted: {removed['title']}")
            except (ValueError, IndexError):
                print("Invalid task number.")

        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-5.")

if __name__ == "__main__":
    main()
