#Write a Python script (e.g., string_manipulation.py) that:
#Prompts the user to enter a sentence.
#Converts the entire sentence to uppercase and prints the result.
#Prints the sentence in reverse order.
#Counts and displays the number of vowels (a, e, i, o, u, regardless of case) present in the sentence.
#Replaces every space in the sentence with a hyphen (-) and prints the modified string.
#Ensure that each output is clearly labeled (for example, “Uppercase:”, “Reversed:”, etc.).

#Write a Python script (e.g., string_manipulation.py) that:
#Prompts the user to enter a sentence.
sentence = input("Enter a sentence: ")
#Converts the entire sentence to uppercase and prints the result.
uppercase_sentence = sentence.upper()
print("Uppercase:", uppercase_sentence)
#Prints the sentence in reverse order.
reversed_sentence = sentence[::-1]
print("Reversed:", reversed_sentence)
#Counts and displays the number of vowels (a, e, i, o, u, regardless of case) present in the sentence.
vowels = "aeiouAEIOU"
vowel_count = sum(1 for char in sentence if char in vowels)
print("Number of vowels:", vowel_count)
#Replaces every space in the sentence with a hyphen (-) and prints the modified string.
modified_sentence = sentence.replace(" ", "-")
print("Modified string:", modified_sentence)