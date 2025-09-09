import json
import os

TASKS_FILE = "tasks.json"

def load_tasks():
    """Loads tasks from the JSON file if it exists."""
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, 'r') as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []  # Return empty list if file is empty or corrupted
    return []

def save_tasks(tasks):
    """Saves the current list of tasks to a JSON file."""
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=4)

def display_tasks(tasks):
    """Displays all tasks in a formatted way."""
    # Clear the console for a cleaner display
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print("--- Your To-Do List ---")
    if not tasks:
        print("Your to-do list is empty.")
    else:
        for i, task in enumerate(tasks, 1):
            status = "✔" if task["completed"] else " "
            print(f"{i}. [{status}] {task['text']}")
    print("-" * 23)

def add_task(tasks):
    """Prompts the user to add a new task."""
    task_text = input("Enter the task description: ").strip()
    if task_text:
        tasks.append({"text": task_text, "completed": False})
        save_tasks(tasks)
        print(f"Task '{task_text}' added.")
    else:
        print("Task description cannot be empty.")

def update_task(tasks):
    """Updates an existing task."""
    try:
        task_num = int(input("Enter the number of the task to update: "))
        if 1 <= task_num <= len(tasks):
            new_text = input(f"Enter the new description for task {task_num}: ").strip()
            if new_text:
                tasks[task_num - 1]["text"] = new_text
                save_tasks(tasks)
                print("Task updated successfully.")
            else:
                print("Task description cannot be empty.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def mark_task_complete(tasks):
    """Marks a task as complete or incomplete."""
    try:
        task_num = int(input("Enter the number of the task to mark as complete/incomplete: "))
        if 1 <= task_num <= len(tasks):
            tasks[task_num - 1]["completed"] = not tasks[task_num - 1]["completed"]
            save_tasks(tasks)
            print("Task status updated.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def delete_task(tasks):
    """Deletes a task from the list."""
    try:
        task_num = int(input("Enter the number of the task to delete: "))
        if 1 <= task_num <= len(tasks):
            removed_task = tasks.pop(task_num - 1)
            save_tasks(tasks)
            print(f"Task '{removed_task['text']}' deleted.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def main():
    """Main function to run the application loop."""
    tasks = load_tasks()
    
    while True:
        display_tasks(tasks)
        print("\nMenu:")
        print("1. Add a new task")
        print("2. Update a task")
        print("3. Mark a task as complete/incomplete")
        print("4. Delete a task")
        print("5. Exit")
        
        choice = input("Choose an option (1-5): ")
        
        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            update_task(tasks)
        elif choice == '3':
            mark_task_complete(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please choose a number between 1 and 5.")
        
        input("\nPress Enter to continue...") # Pause for user to see the result

if __name__ == "__main__":
    main()
