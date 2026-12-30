
# ==========================================
# CS VISION INTERNSHIP - WEEK 1 ASSIGNMENT
# Personal Information and Basic Calculation Program
# ==========================================

# Task 1: Accept Personal Information

print("\n===== PERSONAL INFORMATION =====")

name = input("Enter your name: ")

while True:
    try:
        age = int(input("Enter your age: "))
        if age > 0:
            break
        else:
            print("Age must be greater than zero.")
    except ValueError:
        print("Please enter a valid age.")

city = input("Enter your city: ")


# Task 2: Accept Numerical Input

print("\n===== ENTER NUMBERS =====")

while True:
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        num3 = float(input("Enter third number: "))
        break
    except ValueError:
        print("Invalid input! Please enter numbers only.")


# Task 3: Perform Arithmetic Operations

addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2

if num2 != 0:
    division = num1 / num2
else:
    division = "Cannot divide by zero"


# Task 4: Calculate Total and Average

total = num1 + num2 + num3
average = total / 3


# Task 5: Display Formatted Output

print("\n========== PERSONAL DETAILS ==========")

print(f"Name       : {name}")
print(f"Age        : {age}")
print(f"City       : {city}")

print("\n========== ARITHMETIC OPERATIONS ==========")

print(f"Addition       : {addition}")
print(f"Subtraction    : {subtraction}")
print(f"Multiplication : {multiplication}")
print(f"Division       : {division}")

print("\n========== TOTAL AND AVERAGE ==========")

print(f"Total   : {total}")
print(f"Average : {average:.2f}")


# Task 6: Input Validation
# Age and numerical inputs are validated above.


# Task 7: Meaningful Variables
# Meaningful variable names are used throughout the program.

print("\n===== PROGRAM COMPLETED SUCCESSFULLY =====")
