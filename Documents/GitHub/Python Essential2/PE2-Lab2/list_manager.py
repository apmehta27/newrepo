#Write a Python script (e.g., list_manager.py) that manages a list of integers using a text-based menu. The menu should offer the following options:
#(a) Add a number: Prompt the user for an integer and append it to the list.
#(b) Remove a number: Prompt for an index and attempt to remove the element at that index using list.pop(index).
#(c) Display the list: Print the current list of numbers.
#(d) Quit: Exit the program.
#Use a loop to continuously display the menu until the user chooses to quit.
#Implement error handling using try/except:
#atch errors when a non-integer is entered for the number or index.
#Catch an IndexError if the user provides an invalid index for removal.
#Display clear error messages for any exceptions without terminating the program abruptly.

#Write a Python script (e.g., list_manager.py) that manages a list of integers using a text-based menu. The menu should offer the following options:
#(a) Add a number: Prompt the user for an integer and append it to the list.
#(b) Remove a number: Prompt for an index and attempt to remove the element at that index using list.pop(index).
#(c) Display the list: Print the current list of numbers.
#(d) Quit: Exit the program.

def main():
    # Initialize an empty list to store the integers
    numbers = []

    while True:
        # Display the text-based menu
        print("\n=== Integer List Manager ===")
        print("(a) Add a number")
        print("(b) Remove a number")
        print("(c) Display the list")
        print("(d) Quit")
        
        choice = input("Choose an option (a-d): ").strip().lower()

        # (a) Add a number
        if choice == 'a':
            try:
                num = int(input("Enter an integer to add: "))
                numbers.append(num)
                print(f"Successfully added {num} to the list.")
            except ValueError:
                print("Error: That wasn't a valid integer. Please try again.")

        # (b) Remove a number
        elif choice == 'b':
            if not numbers:
                print("The list is currently empty. Nothing to remove!")
                continue
                
            try:
                # Prompt the user for an index
                index = int(input(f"Enter the index to remove (0 to {len(numbers) - 1}): "))
                # Attempt to pop the element at that index
                removed_num = numbers.pop(index)
                print(f"Successfully removed {removed_num} from index {index}.")
            except ValueError:
                print("Error: Index must be a valid integer.")
            except IndexError:
                print(f"Error: Index out of range. Valid indices are 0 to {len(numbers) - 1}.")

        # (c) Display the list
        elif choice == 'c':
            print(f"Current List: {numbers}")

        # (d) Quit
        elif choice == 'd':
            print("Exiting program. Goodbye!")
            break

        # Handle invalid menu choices
        else:
            print("Invalid option. Please select a, b, c, or d.")

if __name__ == "__main__":
    main()