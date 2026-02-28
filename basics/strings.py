# Strings in python 
# Strings are immutable in pyhton
str = "Strings in python"
print(str)

first_char = str[0]
print(first_char)

# Slicing in python
slice_str = str[0:7]
print(slice_str)

# Hopping (Jump)
num_list = "0123456789"
new_list = num_list[0:7:2] # Slicing number in interval of 2 till num 6
print(new_list)

# Some method of string in pyhton
lower = str.lower()
print(lower)

upper = str.upper()
print(upper)

str2 = "    string with space     "
striped_str = str2.strip()
print(striped_str)

replaced_str = str.replace("String", "Replaced String")
print(replaced_str)

# Convert string into list
string = "one, one, one, two, three, four, five"
list_str = string.split(", ")
print(list_str)

find = string.find("three")
print(find) # Return -1 if not found

print(string.count("one")) # Counting the frequency of one in string

# Order formatting
fruit = "apple"
quantity = 5
order = "I ordered {} baskets of {} fruit"  # These curly braces are called placeholder and variables can be add here 
print(order.format(quantity, fruit))

# Convert list into string
fruit_variety = ["apple", "banana", "kiwi", "papaya"]
print(", ".join(fruit_variety))

print(len(str))

# Iterating in pyhton
for ch in str:
    print(ch)
    
example = "He said, \"Pyhton is awesome\""
print(example)

# Raw String
raw_str = r"hello \n world" # \n will be also print as it is, no new line will be execute bcoz its a raw str
print(raw_str)

path = r"c:\user\mac\python"
print(path)

print("String" in str) # Return true if str includes in String word 
