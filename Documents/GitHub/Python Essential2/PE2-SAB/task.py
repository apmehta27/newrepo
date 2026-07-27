#Define the Task Class
#Create a new module (e.g., task.py) and define a class Task with the following:
#Attributes:
#title: A short description of the task.
#due_date: An optional due date (as a datetime.date object or a string).
#completed: A boolean status indicating whether the task is complete.
#Initializer:
#__init__(self, title, due_date=None, completed=False) to set up the attributes.
#Methods:
#__str__(self): Returns a well-formatted string representation of the task, e.g., "[-] Submit assignment (due 2025-03-10)", where [X] indicates a completed task.



import datetime

class Task:
    def __init__(self, title, due_date=None, completed=False):
        self.title = title
        self.due_date = due_date
        self.completed = completed

    def __str__(self):
        status = "[X]" if self.completed else "[-]"
        due = f" (due {self.due_date})" if self.due_date else ""
        return f"{status} {self.title}{due}"


if __name__ == "__main__":
    # Task with a due date string
    t1 = Task("Submit assignment", due_date="2025-03-10")
    print(t1)  # Output: [-] Submit assignment (due 2025-03-10)

    # Mark as completed
    t1.completed = True
    print(t1)  # Output: [X] Submit assignment (due 2025-03-10)

    # Task without a due date
    t2 = Task("Read chapter 4")
    print(t2)  # Output: [-] Read chapter 4

    