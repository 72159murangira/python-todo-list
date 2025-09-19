# Author: TG Murangira
# File: todo_advanced.py
# Description: An enhanced command-line to-do list application.
# It allows users to add, view, remove, and mark tasks as complete.
# Tasks are stored in a file with their status.

import json
import os

# Define the file where tasks will be stored.
TODO_FILE = "todolist.json"

def load_tasks():
    """
    Loads tasks from a JSON file into a list of dictionaries.
    Each dictionary represents a task with 'text' and 'completed' keys.
    Returns an empty list if the file does not exist.
    """
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    """
    Saves the current list of tasks to the JSON file.
    """
    with open(TODO_FILE, "w") as f:
        json.dump(tasks, f, indent=4)
    print("Tasks saved successfully.")

def view_tasks(tasks, status=None):
    """
    Displays the current list of tasks, optionally filtered by status.
    - 'status' can be 'pending', 'completed', or None for all.
    """
    filtered_tasks = []
    if status == 'pending':
        filtered_tasks = [task for task in tasks if not task['completed']]
        title = "--- Pending To-Do List ---"
    elif status == 'completed':
        filtered_tasks = [task for task in tasks if task['completed']]
        title = "--- Completed Tasks ---"
    else:
        filtered_tasks = tasks
        title = "--- All To-Do List Items ---"

    if not filtered_tasks:
        print(f"\n{title}\nNo tasks to display.")
    else:
        print(f"\n{title}")
        for i, task in enumerate(filtered_tasks, 1):
            status_symbol = "[x]" if task['completed'] else "[ ]"
            print(f"{i}. {status_symbol} {task['text']}")
        print("------------------------------")
    
    total_tasks = len(tasks)
    if total_tasks > 0:
        completed_tasks = sum(1 for task in tasks if task['completed'])
        percentage = (completed_tasks / total_tasks) * 100
        print(f"Progress: {completed_tasks}/{total_tasks} tasks complete ({percentage:.2f}%)")

def add_task(tasks):
    """
    Prompts the user to enter a new task and adds it to the list
    with a default 'completed' status of False.
    """
    task_text = input("Enter the new task: ")
    if task_text:
        new_task = {"text": task_text, "completed": False}
        tasks.append(new_task)
        print(f"Task '{task_text}' added.")
    else:
        print("Task cannot be empty.")

def remove_task(tasks):
    """
    Prompts the user to enter the number of the task to remove.
    Removes the task if the number is valid.
    """
    view_tasks(tasks)
    if not tasks:
        return

    try:
        task_num = int(input("Enter the number of the task to remove: "))
        if 0 < task_num <= len(tasks):
            removed_task = tasks.pop(task_num - 1)
            print(f"Task '{removed_task['text']}' removed.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def complete_task(tasks):
    """
    Prompts the user for a task number and marks it as complete.
    """
    view_tasks(tasks)
    if not tasks:
        return

    try:
        task_num = int(input("Enter the number of the task to mark as complete: "))
        if 0 < task_num <= len(tasks):
            tasks[task_num - 1]['completed'] = True
            print(f"Task '{tasks[task_num - 1]['text']}' marked as complete.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def main():
    """
    The main function to run the application's command loop.
    It loads tasks, displays a menu, and handles user input.
    """
    tasks = load_tasks()

    while True:
        print("\n--- To-Do List Menu (Advanced) ---")
        print("1. View all tasks")
        print("2. View pending tasks")
        print("3. View completed tasks")
        print("4. Add a task")
        print("5. Mark a task as complete")
        print("6. Remove a task")
        print("7. Exit and save")
        choice = input("Enter your choice: ")

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            view_tasks(tasks, status='pending')
        elif choice == "3":
            view_tasks(tasks, status='completed')
        elif choice == "4":
            add_task(tasks)
        elif choice == "5":
            complete_task(tasks)
        elif choice == "6":
            remove_task(tasks)
        elif choice == "7":
            save_tasks(tasks)
            print("Exiting application.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()