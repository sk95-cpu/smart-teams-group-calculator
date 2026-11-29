import math

def divide(num1, num2):
    if num2 == 0:
        return "Error: Cannot divide by zero"
    return num1 / num2


print("Division Calculator")

number1 = float(input("Enter the first number: "))
number2 = float(input("Enter the second number: "))

result = divide(number1, number2)

print("Result:", result)
