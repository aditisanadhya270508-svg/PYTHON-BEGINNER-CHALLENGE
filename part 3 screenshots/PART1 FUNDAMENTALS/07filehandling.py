# 07_file_handling.py

# 1. Write text to a file and read it back
with open("notes.txt", "w") as file:
    file.write("Learning file handling in Python.\n")

with open("notes.txt", "r") as file:
    print("File content:", file.read().strip())

# 2. Save student name and marks, then display
name = input("\nEnter student name: ")
try:
    marks = float(input("Enter student marks: "))
    with open("student_record.txt", "w") as file:
        file.write(f"Name: {name}, Marks: {marks}\n")
except ValueError:
    print("Invalid marks! Please enter a numeric value.")

# 3 & 4. Handle missing or empty file safely
filename = "student_record.txt"
try:
    with open(filename, "r") as file:
        content = file.read().strip()
        if not content:
            print("The file is empty.")
        else:
            print("Saved Student Data ->", content)
except FileNotFoundError:
    print(f"Error: '{filename}' does not exist yet.")