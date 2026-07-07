#Imports the math, random, and platform modules.
#Generates a random integer between 1 and 100 using the random module.
#Calculates the square root of that number using math.sqrt and rounds it down (using math.floor or by converting to an integer).
#Retrieves and prints the system’s OS name and Python version using functions from the platform module.

#Imports the math, random, and platform modules.
import math
import random
import platform

#Generates a random integer between 1 and 100 using the random module.
random_integer = random.randint(1, 100)

#Calculates the square root of that number using math.sqrt and rounds it down (using math.floor or by converting to an integer).
square_root = math.floor(math.sqrt(random_integer))

#Retrieves and prints the system’s OS name and Python version using functions from the platform module.
os_name = platform.system()
python_version = platform.python_version()

print(f"Random Integer: {random_integer}")
print(f"Square Root: {square_root}")
print(f"OS Name: {os_name}")
print(f"Python Version: {python_version}")

#Retrieves and prints the system’s OS name and Python version using functions from the platform module.
os_name = platform.system()
python_version = platform.python_version()

print(f"Random Integer: {random_integer}")
print(f"Square Root: {square_root}")
print(f"OS Name: {os_name}")
print(f"Python Version: {python_version}")

#Your program should print descriptive messages for each output (e.g., “Random Number:”, “Square Root (floored):”, 
# “Operating System:”, “Python Version:”).
print(f"Random Number: {random_integer}")
print(f"Square Root (floored): {square_root}")
print(f"Operating System: {os_name}")
print(f"Python Version: {python_version}")
