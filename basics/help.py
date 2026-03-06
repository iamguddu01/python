# -----------------------------------
# Python Built-in Functions Example
# dir(), dict(), help()
# -----------------------------------

import math  # importing a module for demonstration


# -------------------------------
# 1. dir() function
# -------------------------------
# dir() returns a list of attributes and methods of an object/module

print("Methods available in math module:")
print(dir(math))  # shows all functions inside math module


# -------------------------------
# 2. dict() function
# -------------------------------
# dict() is used to create a dictionary (key-value pairs)

student = dict(name="Govind", age=22, course="Python")

print("\nDictionary created using dict():")
print(student)


# Access dictionary values
print("\nStudent Name:", student["name"])
print("Student Course:", student["course"])


# -------------------------------
# 3. help() function
# -------------------------------
# help() shows documentation for functions, modules, classes etc.

print("\nHelp for math.sqrt function:")
help(math.sqrt)  # shows documentation for sqrt


# -------------------------------
# Example with custom function
# -------------------------------

def add(a, b):
    """This function returns the sum of two numbers"""
    return a + b


print("\nHelp for custom function:")
help(add)  # displays the docstring of add function


# Using the function
result = add(5, 10)
print("\nResult of add function:", result)  