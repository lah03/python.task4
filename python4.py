# loop_tasks.py

# 2. Use for loop to print numbers 1–100
print("Numbers from 1 to 100:")
for i in range(1, 101):
    print(i, end=" ")
print("\n")

# 3. Use while loop for countdown timer
print("Countdown Timer:")
count = 5
while count > 0:
    print(count)
    count -= 1
print("Time's up!\n")

# 4. Implement break and continue
print("Break and Continue Example:")
for i in range(1, 11):
    if i == 3:
        continue   # skip 3
    if i == 8:
        break      # stop loop at 8
    print(i)
print()

# 5. Iterate over string characters
name = "Python"
print("Characters in string:")
for char in name:
    print(char)
print()

# 6. Generate multiplication table
number = 5
print(f"Multiplication Table of {number}:")
for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")
print()

# 7. Use range with steps
print("Even numbers from 2 to 20:")
for i in range(2, 21, 2):
    print(i, end=" ")
print("\n")

# 8. Combine loop with conditions
print("Checking pass/fail status:")
marks_list = [35, 78, 90, 42, 28]

for marks in marks_list:
    if marks >= 40:
        print(marks, "-> Pass")
    else:
        print(marks, "-> Fail")
print()

# 9. Real-world exam example
print("Real-World Exam Result Processing:")
students = {
    "Alice": 85,
    "Bob": 39,
    "Charlie": 72,
    "Diana": 91
}

for name, marks in students.items():
    if marks < 0 or marks > 100:
        print(name, ": Invalid Marks")
    elif marks >= 40:
        if marks >= 90:
            print(name, ": Pass with Distinction 🌟")
        else:
            print(name, ": Pass ✅")
    else:
        print(name, ": Fail ❌")
