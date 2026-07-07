#Write another script (e.g., use_utilities.py) that:
#Imports your custom module using the package name (e.g., from mypackage import utilities).
#Calls both greet and factorial functions and prints their outputs.


#Write another script (e.g., use_utilities.py) that:
#Imports your custom module using the package name (e.g., from mypackage import utilities).

import mypackage.utilities as utilities

print(utilities.greet("Alice"))
print(utilities.factorial(5))