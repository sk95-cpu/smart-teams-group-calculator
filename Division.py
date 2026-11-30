
import math


def divide(num1, num2):
    if num2 == 0:
        return "Error: Cannot divide by zero"

    return num1 / num2


print("Division Calculator")

number1 = input("Enter the first number: ")
number2 = input("Enter the second number: ")

try:
    number1 = float(number1)
    number2 = float(number2)

    result = divide(number1, number2)

    print("Result:", result)

except ValueError:
    print("Error: Please enter numbers only.")