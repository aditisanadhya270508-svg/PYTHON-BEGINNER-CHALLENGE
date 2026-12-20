# 02_operators.py

# 1. Data types
count = 10               # int
price = 99.95            # float
course = "Python"        # str
is_enrolled = True       # bool

print(type(count), type(price), type(course), type(is_enrolled))

# 2. Celsius to Fahrenheit
celsius = float(input("\nEnter temperature in Celsius: "))
fahrenheit = (celsius * 9 / 5) + 32
print(f"{celsius}°C is equal to {fahrenheit}°F")

# 3. Area and perimeter of a rectangle
length = float(input("\nEnter rectangle length: "))
width = float(input("Enter rectangle width: "))
area = length * width
perimeter = 2 * (length + width)
print(f"Area: {area}, Perimeter: {perimeter}")

# 4. Comparison and logical operators
a, b = 15, 20
print("\nComparison & Logical Examples:")
print("a == b:", a == b)
print("a < b:", a < b)
print("a < b and b > 10:", a < b and b > 10)
print("a > b or b == 20:", a > b or b == 20)
print("not (a == b):", not (a == b))