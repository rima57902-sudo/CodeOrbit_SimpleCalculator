
# Simple Calculator
# CodeOrbit Python Internship

# Get numbers from the user
try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    # Get the operator
    operator = input("Enter operator (+, -, *, /): ")

    # Perform calculation
    if operator == "+":
        result = num1 + num2
        print("Result:", result)

    elif operator == "-":
        result = num1 - num2
        print("Result:", result)

    elif operator == "*":
        result = num1 * num2
        print("Result:", result)

    elif operator == "/":
        result = num1 / num2
        print("Result:", result)

    else:
        print("Invalid operator!")

# Handle errors
except ValueError:
    print("Please enter valid numbers!")

except ZeroDivisionError:
    print("Cannot divide by zero!")
