#Write a function validate_age(age) that:
#Accepts a parameter age.
#Raises a ValueError with an appropriate message if the age is not between 0 and 120 (inclusive).
#Write a short script (e.g., age_validator.py) that:
#Prompts the user to enter their age.
#Calls validate_age with the input value.
#Uses try/except to catch the exception if the age is invalid, printing the error message.
#If no exception is raised, prints a message indicating that the age is accepted.


#Write a function validate_age(age) that:
#Accepts a parameter age.
#Raises a ValueError with an appropriate message if the age is not between 0 and 120 (inclusive).
def validate_age(age):
    if not (0 <= age <= 120):
        raise ValueError("Age must be between 0 and 120 (inclusive).")
    return True

#Write a short script (e.g., age_validator.py) that:
#Prompts the user to enter their age.
#Calls validate_age with the input value.
#Uses try/except to catch the exception if the age is invalid, printing the error message.
#If no exception is raised, prints a message indicating that the age is accepted.

def main():
    # Prompt the user to enter their age
    user_input = input("Please enter your age: ").strip()
    
    try:
        # Convert input to integer first to pass down numeric data
        age_value = int(user_input)
        
        # Call validate_age with the integer value
        validate_age(age_value)
        
        # If no exception is raised, print acceptance message
        print(f"Age accepted: {age_value} is a valid age.")
        
    except ValueError as error:
        # Catches either non-integer input or out-of-bounds error from validate_age
        if "invalid literal" in str(error):
            print("Error: Please enter a valid whole number.")
        else:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
