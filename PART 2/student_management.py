import json
import os

DATA_FILE = "students.json"


def load_students():
    """Load student records from JSON file; return empty list if missing or empty."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as file:
            content = file.read().strip()
            if not content:
                return []
            return json.loads(content)
    except (json.JSONDecodeError, IOError):
        return []


def save_students(students):
    """Save the list of student dictionaries to JSON file."""
    with open(DATA_FILE, "w") as file:
        json.dump(students, file, indent=4)


def add_student(students):
    """Collect student details, validate input, and save to file."""
    name = input("Enter student name: ").strip()
    roll_no = input("Enter roll number: ").strip()

    if not name or not roll_no:
        print("Error: Name and roll number cannot be empty.")
        return

    # Check for duplicate roll number
    for s in students:
        if s["roll_no"].lower() == roll_no.lower():
            print("Error: A student with this roll number already exists.")
            return

    try:
        marks_input = input("Enter marks separated by spaces (e.g., 85 90 78): ")
        marks = [float(m) for m in marks_input.split()]
        if not marks:
            print("Error: You must enter at least one mark.")
            return
    except ValueError:
        print("Error: Invalid marks entered. Please enter numbers only.")
        return

    student = {
        "name": name,
        "roll_no": roll_no,
        "marks": marks
    }
    students.append(student)
    save_students(students)
    print(f"Student '{name}' added successfully!")


def view_students(students):
    """Display all saved student records in a clean table format."""
    if not students:
        print("No student records found.")
        return

    print("\n--- All Student Records ---")
    print(f"{'Roll No':<15} {'Name':<20} {'Marks'}")
    print("-" * 55)
    for s in students:
        marks_str = ", ".join(str(m) for m in s["marks"])
        print(f"{s['roll_no']:<15} {s['name']:<20} {marks_str}")
    print("-" * 55)


def search_student(students):
    """Search for a student by roll number."""
    roll_no = input("Enter roll number to search: ").strip()
    for s in students:
        if s["roll_no"].lower() == roll_no.lower():
            print("\nStudent Found:")
            print(f"Name    : {s['name']}")
            print(f"Roll No : {s['roll_no']}")
            print(f"Marks   : {s['marks']}")
            return
    print(f"No student found with roll number '{roll_no}'.")


def calculate_average(students):
    """Calculate and display a specific student's average marks."""
    roll_no = input("Enter roll number to calculate average marks: ").strip()
    for s in students:
        if s["roll_no"].lower() == roll_no.lower():
            avg = sum(s["marks"]) / len(s["marks"])
            print(f"Average marks for {s['name']} ({s['roll_no']}): {avg:.2f}")
            return
    print(f"No student found with roll number '{roll_no}'.")


def main():
    students = load_students()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student by roll number")
        print("4. Calculate average marks")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            calculate_average(students)
        elif choice == "5":
            print("Exiting Student Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()