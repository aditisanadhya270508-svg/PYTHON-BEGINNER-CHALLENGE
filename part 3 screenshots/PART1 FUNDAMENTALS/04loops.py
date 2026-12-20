# 04_loops.py

# 1. Numbers from 1 to 100
print("Numbers 1 to 100:")
for i in range(1, 101):
    print(i, end=" ")
print("\n")

# 2. Multiplication table
table_num = int(input("Enter a number for multiplication table: "))
for i in range(1, 11):
    print(f"{table_num} x {i} = {table_num * i}")

# 3. Sum of numbers from 1 to N
n = int(input("\nEnter N to find sum from 1 to N: "))
total_sum = 0
for i in range(1, n + 1):
    total_sum += i
print(f"Sum from 1 to {n} is {total_sum}")

# 4. Count vowels in a word
word = input("\nEnter a word: ")
vowel_count = 0
for ch in word.lower():
    if ch in "aeiou":
        vowel_count += 1
print("Number of vowels:", vowel_count)

# 5. All prime numbers between 1 and 100
print("\nPrime numbers between 1 and 100:")
for num in range(2, 101):
    is_prime = True
    for div in range(2, int(num ** 0.5) + 1):
        if num % div == 0:
            is_prime = False
            break
    if is_prime:
        print(num, end=" ")
print()