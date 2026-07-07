#Create a new Python file named utilities.py that defines at least the following functions:
#greet(name): Returns a greeting string for the given name.

def greet(name):
    return f"Hello, {name}!"
#factorial(n): Returns the factorial of n (you may use functions from the math module if needed).
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)
    
#Organize utilities.py into a package:
#Create a folder named mypackage and move utilities.py inside it.
#Include an empty __init__.py file in the mypackage folder.  

