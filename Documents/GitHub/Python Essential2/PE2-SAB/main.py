import todolist

def print_menu():
    print("\n" + "=" * 25)
    print("      TODO LIST MENU")
    print("=" * 25)
    print("(A) Add a new task")
    print("(C) Mark a task as completed")
    print("(D) Delete a task")
    print("(L) List all tasks")
    print("(Q) Quit")
    print("=" * 25)

def main():
    # Check for existing tasks and load them on startup
    task_list = todolist.load_tasks()

    while True:
        print_menu()
        choice = input("Choose an option: ").strip().upper()

        if choice == 'A':
            title = input("Enter task title: ").strip()
            if not title:
                print("Task title cannot be empty.")
                continue
            due_date = input("Enter due date (YYYY-MM-DD) or press Enter to skip: ").strip()
            todolist.add_task(task_list, title, due_date if due_date else None)

        elif choice == 'C':
            todolist.list_tasks(task_list)
            if task_list:
                val = input("Enter task number to mark as completed: ").strip()
                if val.isdigit():
                    todolist.complete_task(task_list, int(val))
                else:
                    print("Invalid input. Please enter a valid task number.")

        elif choice == 'D':
            todolist.list_tasks(task_list)
            if task_list:
                val = input("Enter task number to delete: ").strip()
                if val.isdigit():
                    todolist.delete_task(task_list, int(val))
                else:
                    print("Invalid input. Please enter a valid task number.")

        elif choice == 'L':
            todolist.list_tasks(task_list)

        elif choice == 'Q':
            save_choice = input("Would you like to save your task list before quitting? (Y/N): ").strip().upper()
            if save_choice == 'Y':
                todolist.save_tasks(task_list)
            
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose A, C, D, L, or Q.")

if __name__ == "__main__":
    main()