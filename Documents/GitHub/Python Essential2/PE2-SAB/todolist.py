#Create a new module (e.g., todolist.py) that includes functions to manage tasks:
#add_task(task_list, title, due_date=None): Creates a new Task and adds it to the list. If due_date is provided as a string, parse it into a datetime.date (assume format “YYYY-MM-DD”). Use exception handling to catch parsing errors and inform the user.
#complete_task(task_list, index): Marks the task at the given index as completed. If the index is invalid, handle the error gracefully.
#delete_task(task_list, index): Removes the task at the given index. Include error handling for invalid indices.
#list_tasks(task_list): Returns or prints a formatted list of tasks showing index, status, title, and due date. Indicate if a task is overdue by comparing the due date with today’s date.

import csv
import os
from datetime import datetime, date
from task import Task

FILENAME = "tasks.csv"

def parse_date(due_date_input):
    """Helper function to convert string to date object if needed."""
    if isinstance(due_date_input, date):
        return due_date_input
    
    if isinstance(due_date_input, str) and due_date_input.strip():
        try:
            return datetime.strptime(due_date_input.strip(), "%Y-%m-%d").date()
        except ValueError:
            print(f"Warning: Invalid date format '{due_date_input}'. Expected 'YYYY-MM-DD'.")
            return None
            
    return None

def add_task(task_list, title, due_date=None):
    """Creates a new Task and adds it to task_list."""
    parsed_date = parse_date(due_date) if due_date else None
    new_task = Task(title, parsed_date)
    task_list.append(new_task)
    print(f"Added task: '{title}'")

def complete_task(task_list, index):
    """Marks the task at 1-based index as completed."""
    try:
        task = task_list[index - 1]
        task.completed = True
        print(f"Marked task #{index} ('{task.title}') as completed.")
    except (IndexError, TypeError):
        print(f"Error: Invalid task index {index}. Please enter a valid number.")

def delete_task(task_list, index):
    """Removes the task at 1-based index."""
    try:
        removed_task = task_list.pop(index - 1)
        print(f"Deleted task #{index}: '{removed_task.title}'")
    except (IndexError, TypeError):
        print(f"Error: Invalid task index {index}. Please enter a valid number.")

def list_tasks(task_list):
    """Prints a formatted list of tasks, highlighting overdue items."""
    if not task_list:
        print("\nYour to-do list is empty.")
        return

    today = date.today()
    print("\n--- Your Tasks ---")
    for i, task in enumerate(task_list, start=1):
        overdue_flag = ""
        if isinstance(task.due_date, date) and not task.completed and task.due_date < today:
            overdue_flag = " [OVERDUE!]"
            
        print(f"{i}. {task}{overdue_flag}")

def load_tasks(filepath=FILENAME):
    """Loads tasks from a CSV file into a list of Task objects."""
    task_list = []
    if not os.path.exists(filepath):
        print("No saved tasks found. Starting fresh!")
        return task_list

    try:
        with open(filepath, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            for row in reader:
                if not row or len(row) < 3:
                    continue  # Skip empty or malformed rows
                
                title = row[0]
                due_date = parse_date(row[1]) if row[1] else None
                completed = row[2].lower() == "true"
                
                # Reconstruct Task object
                task_list.append(Task(title, due_date=due_date, completed=completed))
        
        print(f"Loaded {len(task_list)} task(s) from '{filepath}'.")
    except (OSError, IOError) as e:
        print(f"Error reading file '{filepath}': {e}")
    
    return task_list

def save_tasks(task_list, filepath=FILENAME):
    """Saves a list of Task objects to a CSV file."""
    try:
        with open(filepath, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            for task in task_list:
                due_str = str(task.due_date) if task.due_date else ""
                writer.writerow([task.title, due_str, task.completed])
        print(f"Tasks saved successfully to '{filepath}'.")
    except (OSError, IOError) as e:
        print(f"Error writing to file '{filepath}': {e}")
