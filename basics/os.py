# Import os module to interact with the operating system
import os


# -----------------------------
# 1. Get Current Working Directory
# -----------------------------
# Returns the current directory where the script is running
print("Current Directory:", os.getcwd())


# -----------------------------
# 2. List Files and Folders
# -----------------------------
# Lists all files and folders in the current directory
print("Files in directory:", os.listdir())


# -----------------------------
# 3. Create a New Directory
# -----------------------------
# Creates a new folder named 'test_folder'
if not os.path.exists("test_folder"):  # check if folder already exists
    os.mkdir("test_folder")
    print("Folder created")


# -----------------------------
# 4. Rename a File
# -----------------------------
# Rename 'old.txt' to 'new.txt' if it exists
if os.path.exists("old.txt"):
    os.rename("old.txt", "new.txt")
    print("File renamed")


# -----------------------------
# 5. Delete a File
# -----------------------------
# Removes a file named 'temp.txt'
if os.path.exists("temp.txt"):
    os.remove("temp.txt")
    print("File deleted")


# -----------------------------
# 6. Join File Paths (Best Practice)
# -----------------------------
# Creates a proper path that works on Windows, Mac, and Linux
file_path = os.path.join("test_folder", "file.txt")
print("Joined path:", file_path)


# -----------------------------
# 7. Check If File Exists
# -----------------------------
# Returns True if file exists
print("File exists:", os.path.exists(file_path))


# -----------------------------
# 8. Get Absolute Path
# -----------------------------
# Converts relative path to full absolute path
print("Absolute Path:", os.path.abspath(file_path))


# -----------------------------
# 9. Get File Size
# -----------------------------
# Prints file size in bytes (if file exists)
if os.path.exists(file_path):
    print("File size:", os.path.getsize(file_path), "bytes")


# -----------------------------
# 10. Environment Variables
# -----------------------------
# Access system environment variables
print("Home Directory:", os.environ.get("HOME"))


# -----------------------------
# 11. Run System Command
# -----------------------------
# Executes a system command (example: list files)
os.system("ls")