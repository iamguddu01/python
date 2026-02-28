# dictionary is a collection of key-value pairs. It is unordered, mutable, and indexed.
# It is defined using curly braces {} and key-value pairs are separated by commas. The keys must be unique and immutable (like strings, numbers, or tuples), while the values can be of any data type.

dict = {"name": "Govind", "age": 25, "city": "Delhi"}
print(dict)

# Accessing values in dictionary
print(dict["name"])
print(dict["age"])
print(dict["city"])

name = dict.get("name") # This is another way to access value in dictionary
print(name)

# Adding new key-value pair in dictionary
dict["country"] = "India"
print(dict)

# Updating value in dictionary
dict["age"] = 26
print(dict)

# Removing key-value pair from dictionary
del dict["city"]
print(dict) 

# Looping through dictionary
for key in dict:
    print(key, ":", dict[key])
    
for key, value in dict.items(): # This is another way to loop through dictionary
    print(key, ":", value)

# Asking dictionary for a key that does not exist will raise a KeyError. To avoid this, you can use the get() method, which returns None if the key is not found.
print(dict.get("city")) # This will return None instead of raising an error 

if "city" in dict:
    print("City is present in dictionary")
else:    print("City is not present in dictionary")

# Length of dictionary
print(len(dict))

print(dict.keys()) # This will return all the keys in dictionary
print(dict.values()) # This will return all the values in dictionary
print(dict.items()) # This will return all the key-value pairs in dictionary as a list of tuples

# Pop method is used to remove a key-value pair from dictionary and return the value of the removed key. If the key is not found, it raises a KeyError.
age = dict.pop("age")
print(age) # This will print the value of age which is 26
print(dict) # This will print the dictionary after removing the age key-value pair  

# Copying a dictionary
copy_dict = dict.copy() # This will create a shallow copy of the dictionary
print(copy_dict)

# nested dictionary is a dictionary that contains another dictionary as a value. It is used to represent complex data structures.
nested_dict = {
    "person1": {"name": "Govind", "age": 25},
    "person2": {"name": "Ram", "age": 30}
}
print(nested_dict)

# Accessing values in nested dictionary
print(nested_dict["person1"]["name"]) # This will print the name of person1
print(nested_dict["person2"]["age"]) # This will print the age of person2   

# Comprehension dictionary is a concise way to create dictionaries. It is similar to list comprehension but uses curly braces {} instead of square brackets [].
squared_dict = {x: x**2 for x in range(10)} # This will create a dictionary where the keys are numbers from 0 to 9 and the values are their squares
print(squared_dict)

# clear method is used to remove all the key-value pairs from dictionary
squared_dict.clear()
print(squared_dict) # This will print an empty dictionary {}