# 05_data_structures.py

# 1. List of five subjects
subjects = ["Mathematics", "Classical Physics", "C Programming", "English", "Electronics"]
print("Subjects:")
for sub in subjects:
    print("-", sub)

# 2. 5 marks: total, average, highest, lowest
marks_list = []
print("\nEnter 5 marks:")
for i in range(5):
    m = float(input(f"Mark {i + 1}: "))
    marks_list.append(m)

print("Total:", sum(marks_list))
print("Average:", sum(marks_list) / len(marks_list))
print("Highest:", max(marks_list))
print("Lowest:", min(marks_list))

# 3. Student dictionary
student = {
    "name": "Aditi Sanadhya",
    "roll_number": "26UAI081",
    "marks": 92.5
}
print("\nStudent Dictionary:", student)

# 4. Search for a name in a list
names = ["Aarav", "Aditi", "Rohan", "Priya", "Kabir"]
search_name = input("\nEnter a name to search: ")
if search_name in names:
    print(f"{search_name} exists in the list.")
else:
    print(f"{search_name} does not exist in the list.")

# 5. Character frequency in a string
text = input("\nEnter a string to count characters: ")
char_freq = {}
for ch in text:
    char_freq[ch] = char_freq.get(ch, 0) + 1

print("Character frequencies:")
for ch, count in char_freq.items():
    print(f"'{ch}': {count}")