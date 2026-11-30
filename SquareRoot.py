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

Choice=0
while Choice!=6:
    print("Choose the application :From Below list\n 1 for Addition \t 2 for Subtraction\t 3 for Multipication \n 4 for Division \t  5 for Square Root and 6 for Exit")
    choice_input = (input("Enter your choice from 1 to 6\n "))
    if not choice_input.isdigit():
         Choice = float(choice_input)
         continue

    if Choice == 1:
                print("you Choice is Adddition")
                num1 = input("Enter first number: ")
                num2 = input("Enter second number: ")
                if num1.isdigit() and num2.isdigit():
                    number1= float(num1)
                    number2 = float(num2)
                    result = number1+number2
                    print("The sum is:", result)
                else:
                    print("Invalid entry! Please enter numbers only.")
    
    elif Choice==2:
            print("Subtraction (-)")
            print("enter the first number")
            print("enter the second number")
    elif Choice==3:
            print("Multipication (*)")
            print("enter the first number")
            print("enter the second number")
    elif Choice==4:
            print("division (/)")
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
    elif Choice==5:
            print("Square Root\n")
            num=  float(input("Enter a number to get its Square Root\n")) 
            print ("You Entered ",+ num)
            if num>0 :
                
                result = math.sqrt(num)
                print("The Squar Root is\n ",+result)
       
    elif Choice==6:
            print("Goood Buuy!!!!")
    else :
            print("invalid Chioce")
    

        
         
         
   

    
    



 