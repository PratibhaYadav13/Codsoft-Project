# Python Program to create a simple calculator

# Three Steps to create a simple calculator:
# 1. Function for each operation
# 2. Take input from the user
# 3. Print the result

# Function to add two numbers
def add(x, y):
    return x + y

# Function to subtract two numbers
def subtract(x, y):
    return x - y

# Function to multiply two numbers
def multiply(x, y):
    return x * y

# Function to divide two numbers
def divide(x, y):
    if y != 0:
        return x / y
    else:
        return "Error! Division by zero is not allowed."

# Function to calculate the average of two numbers
def Average(x, y):
    return (x + y)/2

# Step2: Take input from the user
print("Please select operation:\n " "1. Addition\n" \
      "2. Subtration\n" \
      "3. Multiplication\n" \
      "4. Division\n" \
      "5. Average\n" )


while True:
    choice = input("Enter choice (1/2/3/4/5): ")

    if choice in ['1', '2', '3', '4', '5']:
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))

# Step3: Print the result
        if choice == '1':
            print(f"{num1} + {num2} = {add(num1, num2)}")
        elif choice == '2':
            print(f"{num1} - {num2} = {subtract(num1, num2)}")
        elif choice == '3':
            print(f"{num1} * {num2} = {multiply(num1, num2)}")
        elif choice == '4':
            print(f"{num1} / {num2} = {divide(num1, num2)}")
        elif choice == '5':
            print(f"Average of {num1} and {num2} = {Average(num1, num2)}")
    else:
        print("Invalid input. Please enter a valid choice.")

    next_calculation = input("Do you want to perform another calculation? (yes/no): ")
    if next_calculation.lower() != "yes":
        break