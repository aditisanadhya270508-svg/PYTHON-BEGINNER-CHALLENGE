# 06_functions.py

# 1. Largest of three numbers
def largest_of_three(a, b, c):
    return max(a, b, c)

# 2. Check if prime
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

# 3. Average of a list of marks
def calculate_average(marks):
    if not marks:
        return 0
    return sum(marks) / len(marks)

# 4. Modular calculator functions
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

# Testing the functions
print("Largest of (12, 45, 29):", largest_of_three(12, 45, 29))
print("Is 17 prime?:", is_prime(17))
print("Average of [80, 90, 85]:", calculate_average([80, 90, 85]))
print("Calculator 10 + 5:", add(10, 5))
print("Calculator 10 / 2:", divide(10, 2))