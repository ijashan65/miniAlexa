def calculate():
    print("\n --- Mini Alexa Calculator ---")

    try : 
        num1 = float(input("Enter first number"))

        operator = input("choose a operator (+,-,*, /) : ")

        num2 = float(input("Enter second number: "))

        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 == 0:
                print("Mini Alexa: Cannot divide by Zero.")
                return 
            result = num1 / num2

        else : 
            print("Mini Alexa : Invalid operator.")
            return

        print(f"Mini Alexa : the result is {result}")
       

    except ValueError:
        print("Mini Alexa : Please Enter valid numbers.")
