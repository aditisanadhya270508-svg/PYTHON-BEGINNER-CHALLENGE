# 01_basics.py

# 1. Print personal introduction
print("Name: Aditi Sanadhya")
print("Branch: Artificial Intelligence")
print("Year: 1st Year")
print("Intro: Learning Python fundamentals and building practical projects.\n")

# 2. Student variables
student_name = "Aditi Sanadhya"
roll_number = "26UAI081"
age = 18
cgpa = 9.1

print(f"Student Name: {student_name}")
print(f"Roll Number: {roll_number}")
print(f"Age: {age}")
print(f"CGPA: {cgpa}\n")

# 3. Arithmetic with two user inputs
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Sum:", num1 + num2)
print("Difference:", num1 - num2)
print("Product:", num1 * num2)
if num2 != 0:
    print("Quotient:", num1 / num2)
else:
    print("Quotient: Cannot divide by zero")