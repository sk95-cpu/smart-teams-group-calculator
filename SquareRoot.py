import math
 # recieve the input form user
    #  1:- if the user input 1 the user should enter two numbers to add 
     #check if the user enter a number not text and symbols
    # print the addition of two number    //// ****Sean Kawara****
   
    # number1 plus number2
    # comment: 
# end if
# we can use a catch case statement or if statement for menue selection
# we should use a loop to print the menue again after each application 

#  2:- if the user input 2 the user should enter two numbers to subtract

    #check if the user enter a number not text and symbols
    # print the result of subtruction of two number /// ****Sbtruction****
#  3:- if the user input 3 the user should enter two numbers to multiply

    #check if the user enter a number not text and symbols//// ****Abel Daniel****
    # print the result  of multipication of two number
#  4:- if the user input 4 the user should enter two numbers to devide

    #check if the user enter a number not text and symbols
    # print the result  of division  two number/// ****Tahsin****
#  5:- if the user input 5 the user should enter one  numbers to get the sqaure root of the entered number 

    #check if the user enter a number not text and symbols
    # print the sqaure root  of  the number /// ****Mohammad Adeli****

import math

Choice = 0

while Choice != 6:

    print("\nChoose the application from the list below:")
    print("1 for Addition")
    print("2 for Subtraction")
    print("3 for Multiplication")
    print("4 for Division")
    print("5 for Square Root")
    print("6 for Exit")

    Choice = int(input("\nEnter your choice from 1 to 6: "))

    if Choice == 1:
        print("\nAddition")

        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        result = num1 + num2
        print("The sum is:", result)

    elif Choice == 2:
        print("\nSubtraction")

        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        result = num1 - num2
        print("The difference is:", result)

    elif Choice == 3:
        print("\nMultiplication")

        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        result = num1 * num2
        print(num1, "*", num2, "=", result)

    elif Choice == 4:
        print("\nDivision")

        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if num2 == 0:
            print("Error: Cannot divide by zero")
        else:
            result = num1 / num2
            print("Result:", result)

    elif Choice == 5:
        print("\nSquare Root")

        num = float(input("Enter a number: "))

        if num >= 0:
            result = math.sqrt(num)
            print("The Square Root is:", result)
        else:
            print("Cannot calculate the square root of a negative number")

    elif Choice == 6:
        print("Good Bye!")

    else:
        print("Invalid choice. Please enter a number from 1 to 6.")

        
         
         
   

    
    



 