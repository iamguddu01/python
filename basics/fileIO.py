# -----------------------------
# FILE I/O IN PYTHON
# -----------------------------

# 1. Writing to a file
# 'w' mode creates a file if it does not exist
# If file exists, it overwrites the content

file = open("example.txt", "w")
file.write("Hello Govind\n")
file.write("Learning Python File I/O")
file.close()  # Always close the file


# -----------------------------
# 2. Reading a file
# -----------------------------

file = open("example.txt", "r")
content = file.read()  # reads entire file
print(content)
file.close()


# -----------------------------
# 3. Reading line by line
# -----------------------------

file = open("example.txt", "r")

for line in file:
    print(line.strip())  # strip removes newline

file.close()


# -----------------------------
# 4. Appending to a file
# -----------------------------

# 'a' mode adds content without deleting existing data
file = open("example.txt", "a")
file.write("\nThis line is appended")
file.close()


# -----------------------------
# 5. Using with statement (BEST PRACTICE)
# -----------------------------

# Automatically closes file
with open("example.txt", "r") as file:
    data = file.read()
    print(data)


# -----------------------------
# 6. Read only first few characters
# -----------------------------

with open("example.txt", "r") as file:
    data = file.read(5)  # reads first 5 characters
    print(data)


# -----------------------------
# 7. Read lines as list
# -----------------------------

with open("example.txt", "r") as file:
    lines = file.readlines()  # returns list of lines
    print(lines)
    
    
    
    
# Create a file and write some data
# Seek and tell     
with open("sample.txt", "w") as f:
    f.write("Hello Python File Handling")


# Open file in read mode
with open("sample.txt", "r") as f:

    # Read first 5 characters
    data = f.read(5)
    print("Read:", data)

    # tell() shows current cursor position
    print("Current position:", f.tell())

    # Move cursor to beginning of file
    f.seek(0)

    # Read again from start
    data = f.read(5)
    print("After seek:", data)